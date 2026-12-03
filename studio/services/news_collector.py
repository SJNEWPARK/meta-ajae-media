"""실시간 한국 뉴스 수집(Bing News RSS + Google News RSS 폴백) 및 실제 기사 본문 추출 모듈.

Bing News RSS는 Google News와 달리:
1) RSS 자체에 2~4문장의 실제 기사 요약(description)을 포함하고,
2) 실제 언론사 원문 URL(url= 파라미터)을 바로 추출할 수 있어 기사 본문 전체를 안정적으로 읽어올 수 있습니다.
"""

from __future__ import annotations

import html
import json
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from html.parser import HTMLParser
from typing import Any
from urllib.parse import parse_qs, quote_plus, unquote, urlparse

import feedparser
import requests

BING_NEWS_RSS_TEMPLATE = (
    "https://www.bing.com/news/search?q={query}&format=rss&mkt=ko-KR&setlang=ko"
)
GOOGLE_NEWS_RSS_TEMPLATE = (
    "https://news.google.com/rss/search?q={query}&hl=ko&gl=KR&ceid=KR:ko"
)

BROWSER_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ko-KR,ko;q=0.9,en-US;q=0.8",
}

DEMO_NEWS_ITEMS: list[dict[str, Any]] = [
    {
        "id": "demo-1",
        "keyword": "AI 반도체",
        "title": "글로벌 빅테크 AI 데이터센터 투자 확대…국내 HBM 공급 경쟁 본격화",
        "summary": "글로벌 빅테크 기업들이 차세대 AI 추론용 데이터센터 증설에 수십조 원을 투입하면서 고대역폭메모리(HBM) 수요가 다시 급증하고 있습니다. 국내 반도체 업계는 차세대 패키징 수율 확보와 장기 공급 계약 확대에 사활을 걸고 있습니다.",
        "source": "데모 트렌드",
        "published": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "link": "",
    },
    {
        "id": "demo-2",
        "keyword": "부동산",
        "title": "서울 주요 재건축 단지 분담금 변수…조합원 실부담액 따져보니",
        "summary": "원자재 가격과 인건비 상승으로 3.3㎡당 공사비가 급등하면서 서울 주요 재건축 단지의 추정 분담금이 수억 원대로 불어나고 있습니다. 전문가들은 용적률과 일반분양 물량 비중을 꼼꼼히 따져봐야 한다고 조언합니다.",
        "source": "데모 트렌드",
        "published": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "link": "",
    },
]


def _clean_html(raw: str) -> str:
    text = re.sub(r"<script[^>]*>.*?</script>", " ", raw or "", flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def _unwrap_real_url(link: str) -> str:
    """Bing News 리디렉션 URL(apiclick.aspx?...&url=https%3a%2f%2f...)에서 실제 언론사 URL을 추출한다."""
    if not link:
        return ""
    parsed = urlparse(link)
    qs = parse_qs(parsed.query)
    if "url" in qs and qs["url"]:
        return unquote(qs["url"][0])
    return link


ARTICLE_MAX_CHARS = 6000

# 본문과 무관한 줄(저작권 안내, 구독 유도 등)을 거르는 단어
_SKIP_WORDS = (
    "무단 전재", "무단전재", "재배포 금지", "재배포금지", "저작권자", "Copyright", "copyright",
    "구독하기", "로그인", "회원가입", "개인정보", "쿠키", "댓글을 입력", "기사제보", "제보하기",
    "카카오톡", "페이스북", "트위터", "공유하기", "URL 복사", "글자크기", "인쇄하기",
)

# 한국 언론사에서 자주 쓰는 본문 영역 id/class 이름
_CONTAINER_HINTS = (
    "articlebody", "article_body", "article-body", "article-view-content", "article_view",
    "dic_area", "newsct_article", "article_txt", "articletxt", "article-text", "article_text",
    "news_cnt", "news-content", "news_content", "article-content", "article_content",
    "story-news", "art_body", "view_cont", "cont_body", "news_body", "newsview",
    "txt_area", "view_txt", "article_con", "news_txt",
)


class _ArticleTextParser(HTMLParser):
    """표준 라이브러리만으로 기사 본문 영역의 문단 텍스트를 뽑는 간단한 파서."""

    SKIP_TAGS = {
        "script", "style", "noscript", "nav", "header", "footer", "aside", "form",
        "button", "figcaption", "iframe", "svg", "select", "option", "template",
    }
    BLOCK_TAGS = {
        "p", "div", "li", "h1", "h2", "h3", "h4", "section", "article",
        "tr", "td", "blockquote", "dd", "dt", "figure", "table", "ul", "ol",
    }
    VOID_TAGS = {
        "br", "img", "meta", "link", "input", "hr", "source", "wbr", "area", "base", "col", "embed",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool, bool]] = []
        self.skip_depth = 0
        self.container_depth = 0
        self.all_blocks: list[str] = []
        self.container_blocks: list[str] = []
        self._buf: list[str] = []
        self._buf_in_container = False

    def _flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
        if text:
            self.all_blocks.append(text)
            if self._buf_in_container:
                self.container_blocks.append(text)
        self._buf = []
        self._buf_in_container = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in self.VOID_TAGS:
            if tag == "br":
                self._flush()
            return
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        id_class = f"{attr_map.get('id', '')} {attr_map.get('class', '')}".lower()
        is_skip = tag in self.SKIP_TAGS
        is_container = (
            tag == "article"
            or attr_map.get("itemprop", "").lower() == "articlebody"
            or any(hint in id_class for hint in _CONTAINER_HINTS)
        )
        if tag in self.BLOCK_TAGS:
            self._flush()
        self.stack.append((tag, is_skip, is_container))
        if is_skip:
            self.skip_depth += 1
        if is_container:
            self.container_depth += 1

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.VOID_TAGS:
            return
        if not any(t == tag for t, _, _ in self.stack):
            return
        if tag in self.BLOCK_TAGS:
            self._flush()
        while self.stack:
            t, is_skip, is_container = self.stack.pop()
            if is_skip:
                self.skip_depth -= 1
            if is_container:
                self.container_depth -= 1
            if t == tag:
                break

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        self._buf.append(data)
        if self.container_depth > 0:
            self._buf_in_container = True

    def close(self) -> None:
        super().close()
        self._flush()


def _iter_jsonld_objects(node: Any):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from _iter_jsonld_objects(value)
    elif isinstance(node, list):
        for item in node:
            yield from _iter_jsonld_objects(item)


def _extract_jsonld(raw_html: str) -> dict[str, str]:
    """JSON-LD(schema.org NewsArticle)에서 articleBody, 발행일, 매체명을 꺼낸다."""
    found = {"body": "", "published": "", "publisher": "", "headline": ""}
    for block in re.findall(
        r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
        raw_html,
        flags=re.DOTALL | re.IGNORECASE,
    ):
        try:
            data = json.loads(block.strip(), strict=False)
        except Exception:
            continue
        for obj in _iter_jsonld_objects(data):
            body = obj.get("articleBody")
            if isinstance(body, str) and len(body) > len(found["body"]):
                found["body"] = html.unescape(body)
            if not found["published"] and isinstance(obj.get("datePublished"), str):
                found["published"] = obj["datePublished"]
            if not found["headline"] and isinstance(obj.get("headline"), str):
                found["headline"] = html.unescape(obj["headline"])
            pub = obj.get("publisher")
            if not found["publisher"] and isinstance(pub, dict) and isinstance(pub.get("name"), str):
                found["publisher"] = pub["name"]
    return found


def _meta_content(raw_html: str, *names: str) -> str:
    for name in names:
        pattern = (
            r'<meta[^>]+(?:property|name)=["\']' + re.escape(name) + r'["\'][^>]*content=["\']([^"\']*)["\']'
        )
        match = re.search(pattern, raw_html, flags=re.IGNORECASE)
        if not match:
            pattern_rev = (
                r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:property|name)=["\']' + re.escape(name) + r'["\']'
            )
            match = re.search(pattern_rev, raw_html, flags=re.IGNORECASE)
        if match and match.group(1).strip():
            return html.unescape(match.group(1)).strip()
    return ""


def _clean_lines(blocks: list[str], min_len: int) -> list[str]:
    cleaned: list[str] = []
    seen: set[str] = set()
    for block in blocks:
        txt = block.strip()
        if len(txt) < min_len or txt in seen:
            continue
        if any(w in txt for w in _SKIP_WORDS):
            continue
        # 기자 이메일 한 줄, "OOO 기자" 한 줄 같은 바이라인 제거
        if len(txt) < 60 and (re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", txt) or txt.endswith("기자")):
            continue
        seen.add(txt)
        cleaned.append(txt)
    return cleaned


def fetch_article(url: str, max_chars: int = ARTICLE_MAX_CHARS) -> dict[str, str]:
    """실제 언론사 기사 페이지에서 본문·발행일·매체명을 추출한다.

    우선순위: ① JSON-LD articleBody → ② 본문 영역(id/class) 문단 → ③ 페이지 전체 문단.
    """
    empty = {"text": "", "published": "", "publisher": "", "headline": "", "url": ""}
    real_url = _unwrap_real_url(url)
    if not real_url or not real_url.startswith("http"):
        return empty
    # Google News JS 리디렉션 링크는 직접 요청해도 본문이 나오지 않음
    if "news.google.com" in real_url:
        return empty

    try:
        resp = requests.get(real_url, headers=BROWSER_HEADERS, allow_redirects=True, timeout=8)
        if not resp.ok:
            return empty
        # 한글 인코딩 자동 보정 (EUC-KR / UTF-8)
        if not resp.encoding or resp.encoding.lower() in ("iso-8859-1", "latin-1"):
            resp.encoding = resp.apparent_encoding or "utf-8"
        raw_html = resp.text
    except Exception:
        return empty

    jsonld = _extract_jsonld(raw_html)
    desc = _meta_content(raw_html, "og:description", "description")
    published = jsonld["published"] or _meta_content(
        raw_html, "article:published_time", "og:article:published_time", "pubdate", "date"
    )
    publisher = jsonld["publisher"] or _meta_content(raw_html, "og:site_name")
    headline = jsonld["headline"] or _meta_content(raw_html, "og:title")

    def _total(lines: list[str]) -> int:
        return sum(len(x) for x in lines)

    # ① JSON-LD articleBody: 줄바꿈 없이 한 덩어리인 경우가 많아 문장 단위로 거른 뒤 다시 묶는다
    jsonld_lines: list[str] = []
    if jsonld["body"]:
        sentences = _clean_lines(re.split(r"\n+|(?<=[.!?])\s+", jsonld["body"]), min_len=2)
        chunk = ""
        for sent in sentences:
            chunk = f"{chunk} {sent}".strip()
            if len(chunk) >= 250:
                jsonld_lines.append(chunk)
                chunk = ""
        if chunk:
            jsonld_lines.append(chunk)

    if _total(jsonld_lines) >= 200:
        body_lines = jsonld_lines
    else:
        # ② 본문 영역(id/class) 문단 → ③ 페이지 전체 문단
        parser = _ArticleTextParser()
        try:
            parser.feed(raw_html)
            parser.close()
        except Exception:
            pass
        container_lines = _clean_lines(parser.container_blocks, min_len=20)
        page_lines = _clean_lines(parser.all_blocks, min_len=40)
        if _total(container_lines) >= 200:
            body_lines = container_lines
        else:
            body_lines = max((jsonld_lines, container_lines, page_lines), key=_total)

    parts: list[str] = []
    if desc and not any(desc[:30] in line for line in body_lines):
        parts.append(desc)
    total = sum(len(p) for p in parts)
    for line in body_lines:
        if total >= max_chars:
            break
        parts.append(line)
        total += len(line)

    return {
        "text": "\n".join(parts).strip()[:max_chars],
        "published": published,
        "publisher": publisher,
        "headline": headline,
        "url": real_url,
    }


def fetch_article_body(url: str, max_chars: int = ARTICLE_MAX_CHARS) -> str:
    """(이전 버전 호환) 기사 본문 텍스트만 돌려준다."""
    return fetch_article(url, max_chars=max_chars)["text"]


_TITLE_STOPWORDS = {
    "속보", "단독", "종합", "영상", "포토", "사진", "현장", "오늘", "이번", "관련", "있다", "없다",
}


def _title_tokens(title: str) -> list[str]:
    text = re.sub(r"[\[\(【<].*?[\]\)】>]", " ", title or "")
    text = re.sub(r"[\"'‘’“”…·,.!?:;~|/\-]", " ", text)
    tokens = []
    for tok in text.split():
        tok = re.sub(r"(은|는|이|가|을|를|의|에|에서|으로|로|와|과|도|만)$", "", tok)
        if len(tok) >= 2 and tok not in _TITLE_STOPWORDS and tok not in tokens:
            tokens.append(tok)
    return tokens


def find_related_articles(
    title: str,
    exclude_links: list[str] | None = None,
    limit: int = 2,
) -> list[dict[str, str]]:
    """같은 사건을 다룬 다른 매체 기사를 찾아 본문까지 가져온다 (Bing News RSS 기준)."""
    tokens = _title_tokens(title)
    if len(tokens) < 2:
        return []
    query = " ".join(tokens[:5])
    exclude = {(_unwrap_real_url(l) or "").split("?")[0] for l in (exclude_links or []) if l}

    candidates = _parse_feed_entries(
        BING_NEWS_RSS_TEMPLATE.format(query=quote_plus(query)), query, 8, set(), "Bing News"
    )
    picked: list[dict[str, Any]] = []
    for item in candidates:
        link = item.get("link") or ""
        if not link or "news.google.com" in link or link.split("?")[0] in exclude:
            continue
        overlap = len(set(_title_tokens(item["title"])) & set(tokens))
        if overlap >= 2:
            picked.append(item)
        if len(picked) >= limit + 2:
            break

    if not picked:
        return []

    with ThreadPoolExecutor(max_workers=4) as pool:
        fetched = list(pool.map(lambda it: (it, fetch_article(it["link"])), picked))

    results: list[dict[str, str]] = []
    for item, art in fetched:
        if len(art["text"]) < 300:
            continue
        results.append(
            {
                "source": art["publisher"] or item.get("source", ""),
                "title": art["headline"] or item.get("title", ""),
                "published": art["published"] or item.get("published", ""),
                "link": art["url"] or item.get("link", ""),
                "text": art["text"],
            }
        )
        if len(results) >= limit:
            break
    return results


def collect_article_bundle(
    title: str,
    summary: str = "",
    link: str = "",
    source: str = "",
    published: str = "",
    find_related: bool = True,
    related_limit: int = 2,
) -> dict[str, Any]:
    """AI에 넘길 <기사> 묶음을 만든다: 원 기사 본문 + 같은 사건을 다룬 다른 매체 기사."""
    articles: list[dict[str, str]] = []

    main = fetch_article(link) if link else {"text": "", "published": "", "publisher": "", "headline": "", "url": ""}
    main_text = main["text"]
    rss_summary = (summary or "").strip()
    if rss_summary and rss_summary != title and rss_summary[:40] not in main_text:
        main_text = f"{rss_summary}\n{main_text}".strip() if main_text else rss_summary
    articles.append(
        {
            "source": main["publisher"] or source,
            "title": title,
            "published": main["published"] or published,
            "link": main["url"] or link,
            "text": main_text or title,
        }
    )

    if find_related and link:
        try:
            articles.extend(find_related_articles(title, exclude_links=[link], limit=related_limit))
        except Exception:
            pass

    blocks = []
    for idx, art in enumerate(articles, start=1):
        header = f"[기사 {idx}] 매체: {art['source'] or '미상'} / 날짜: {art['published'] or '미상'}\n제목: {art['title']}"
        blocks.append(f"{header}\n{art['text']}")
    text = "\n\n".join(blocks)

    return {
        "text": text,
        "total_chars": sum(len(a["text"]) for a in articles),
        "articles": [
            {k: a[k] for k in ("source", "title", "published", "link")} | {"chars": len(a["text"])}
            for a in articles
        ],
    }


def _parse_feed_entries(url: str, keyword: str, limit: int, seen_titles: set[str], source_default: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    try:
        resp = requests.get(url, headers=BROWSER_HEADERS, timeout=8)
        feed = feedparser.parse(resp.content if resp.ok else url)
        entries = getattr(feed, "entries", []) or []
    except Exception:
        entries = []

    for entry in entries:
        if len(items) >= limit:
            break
        raw_title = _clean_html(getattr(entry, "title", ""))
        if not raw_title or raw_title in seen_titles:
            continue
        seen_titles.add(raw_title)

        source_name = ""
        if hasattr(entry, "source") and isinstance(entry.source, dict):
            source_name = entry.source.get("title", "")
        elif hasattr(entry, "news_source"):
            source_name = str(getattr(entry, "news_source", "")).strip()

        title = raw_title
        if " - " in raw_title and not source_name:
            parts = raw_title.rsplit(" - ", 1)
            title, source_name = parts[0].strip(), parts[1].strip()

        summary = _clean_html(getattr(entry, "summary", "") or getattr(entry, "description", ""))
        published = getattr(entry, "published", "") or ""
        raw_link = getattr(entry, "link", "") or ""
        real_link = _unwrap_real_url(raw_link)

        items.append(
            {
                "id": f"news-{len(seen_titles)}",
                "keyword": keyword,
                "title": title,
                "summary": summary or title,
                "source": source_name or source_default,
                "published": published,
                "link": real_link,
            }
        )
    return items


def fetch_google_news(
    keywords: list[str],
    limit_per_keyword: int = 4,
    fallback_to_demo: bool = True,
) -> list[dict[str, Any]]:
    """Bing News RSS(본문 요약+실제 언론사 URL 포함)를 우선 수집하고, 부족하면 Google News RSS로 보완한다."""
    results: list[dict[str, Any]] = []
    seen_titles: set[str] = set()

    for kw in keywords:
        keyword = kw.strip()
        if not keyword:
            continue

        # 1순위: Bing News RSS (실제 요약문 + 직접 언론사 링크 제공)
        bing_url = BING_NEWS_RSS_TEMPLATE.format(query=quote_plus(keyword))
        kw_items = _parse_feed_entries(bing_url, keyword, limit_per_keyword, seen_titles, "Bing News")

        # 2순위: 부족하면 Google News RSS 폴백
        if len(kw_items) < limit_per_keyword:
            remain = limit_per_keyword - len(kw_items)
            google_url = GOOGLE_NEWS_RSS_TEMPLATE.format(query=quote_plus(keyword))
            kw_items.extend(_parse_feed_entries(google_url, keyword, remain, seen_titles, "Google News"))

        results.extend(kw_items)

    if not results and fallback_to_demo:
        return DEMO_NEWS_ITEMS

    return results
