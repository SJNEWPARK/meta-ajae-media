/* 메타아재 카드뉴스 스튜디오 (@metamon.zip) — 5종 매거진 레이아웃 + 자유 텍스트 위치 조절
   v1.3: 제목·부제·출처를 자르지 않고 줄바꿈/자동 축소, 내용 길이에 맞춰 사진 높이 조절,
         품질 검사 경고·대체 모델·기사 본문 길이를 로그에 표시 */

const state = {
  panelCount: 5,
  seriesTitle: "",
  panels: [],
  selectedIndex: -1,
  config: {},
  avatarImg: null,
  charImg: null,
};

const FONT_STACK = "'Pretendard', 'Apple SD Gothic Neo', 'Noto Sans KR', 'Malgun Gothic', sans-serif";

const el = {
  pillGemini: document.getElementById("pillGemini"),
  pillImageGen: document.getElementById("pillImageGen"),
  pillHost: document.getElementById("pillHost"),
  pillIg: document.getElementById("pillIg"),
  keywordInput: document.getElementById("keywordInput"),
  newsList: document.getElementById("newsList"),
  canvasGrid: document.getElementById("canvasGrid"),
  seriesTitleDisplay: document.getElementById("seriesTitleDisplay"),
  btnRefreshNews: document.getElementById("btnRefreshNews"),
  btnSearchNews: document.getElementById("btnSearchNews"),
  btnGenerateCustom: document.getElementById("btnGenerateCustom"),
  customTitle: document.getElementById("customTitle"),
  customSummary: document.getElementById("customSummary"),
  chkGenImages: document.getElementById("chkGenImages"),
  chkMetaChar: document.getElementById("chkMetaChar"),
  chkAiLabel: document.getElementById("chkAiLabel"),
  btnDownloadAll: document.getElementById("btnDownloadAll"),
  btnPublishIg: document.getElementById("btnPublishIg"),
  selectedPanelTag: document.getElementById("selectedPanelTag"),
  editLayout: document.getElementById("editLayout"),
  editTextPos: document.getElementById("editTextPos"),
  editStage: document.getElementById("editStage"),
  editHeadline: document.getElementById("editHeadline"),
  lblPointsOrSub: document.getElementById("lblPointsOrSub"),
  editPoints: document.getElementById("editPoints"),
  editAjaeComment: document.getElementById("editAjaeComment"),
  editSources: document.getElementById("editSources"),
  editDisclaimer: document.getElementById("editDisclaimer"),
  editMood: document.getElementById("editMood"),
  editSubject: document.getElementById("editSubject"),
  editSubjectEn: document.getElementById("editSubjectEn"),
  editCredit: document.getElementById("editCredit"),
  btnFindPhoto: document.getElementById("btnFindPhoto"),
  editAjaeLine: document.getElementById("editAjaeLine"),
  editPrompt: document.getElementById("editPrompt"),
  btnRegenImage: document.getElementById("btnRegenImage"),
  filePanelImage: document.getElementById("filePanelImage"),
  captionInput: document.getElementById("captionInput"),
  chkDryRun: document.getElementById("chkDryRun"),
  logConsole: document.getElementById("logConsole"),
};

// 실제 메타아재 프로필 이미지 로드
const avatarLoader = new Image();
avatarLoader.onload = () => {
  state.avatarImg = avatarLoader;
  if (state.panels.length) renderCanvasGrid();
};
avatarLoader.src = "/static/assets/meta_ajae_profile.png";

// ── 메타아재 캐릭터: 카드 분위기(ajae_mood)에 맞는 표정 + 기울기 + 효과 + 말풍선 ──
const AJAE_MOODS = {
  smile: { face: "smile", label: "기본", rot: -3, dy: 0, fx: [] },
  happy: { face: "happy", label: "기쁨", rot: 7, dy: -16, fx: ["sparkles"] },
  surprised: { face: "surprised", label: "놀람", rot: -8, dy: -8, fx: ["exclaim", "burst"] },
  sad: { face: "sad", label: "슬픔", rot: 0, dy: 12, fx: ["tear", "gloom"] },
  mourning: { face: "serious", label: "추모", rot: 0, dy: 6, fx: ["ribbon"] },
  serious: { face: "serious", label: "진지", rot: -2, dy: 0, fx: [] },
  worried: { face: "worried", label: "걱정", rot: 4, dy: 6, fx: ["sweat", "gloom"] },
  angry: { face: "angry", label: "화남", rot: -5, dy: 0, fx: ["anger", "shake"] },
  thinking: { face: "thinking", label: "생각", rot: 8, dy: 0, fx: ["question"] },
};

const AJAE_FACES = ["smile", "happy", "surprised", "sad", "serious", "worried", "angry", "thinking"];
state.charImgs = {};
AJAE_FACES.forEach((face) => {
  const img = new Image();
  img.onload = () => {
    state.charImgs[face] = img;
    if (face === "smile") state.charImg = img;
    if (state.panels.length) renderCanvasGrid();
  };
  img.src = `/static/assets/ajae/${face}.png`;
});

function showChar() {
  return Boolean(state.charImg) && (!el.chkMetaChar || el.chkMetaChar.checked);
}

function moodOf(panel) {
  return AJAE_MOODS[(panel && panel.ajae_mood) || "smile"] || AJAE_MOODS.smile;
}

function drawStar(ctx, x, y, r, color) {
  ctx.save();
  ctx.fillStyle = color;
  ctx.beginPath();
  for (let i = 0; i < 8; i++) {
    const ang = (Math.PI / 4) * i - Math.PI / 2;
    const rr = i % 2 === 0 ? r : r * 0.32;
    ctx.lineTo(x + Math.cos(ang) * rr, y + Math.sin(ang) * rr);
  }
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

function drawDrop(ctx, x, y, r, color) {
  ctx.save();
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(x, y - r * 1.9);
  ctx.bezierCurveTo(x + r * 0.9, y - r * 0.6, x + r, y + r * 0.2, x, y + r);
  ctx.bezierCurveTo(x - r, y + r * 0.2, x - r * 0.9, y - r * 0.6, x, y - r * 1.9);
  ctx.fill();
  ctx.fillStyle = "rgba(255,255,255,0.75)";
  ctx.beginPath();
  ctx.ellipse(x - r * 0.35, y - r * 0.1, r * 0.18, r * 0.32, -0.4, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

// 캐릭터 좌표계(왼쪽 위 0,0 / 폭 w, 높이 h) 안에서 효과를 그린다
function drawMoodEffects(ctx, fx, w, h) {
  const lw = Math.max(3, w * 0.018);
  fx.forEach((name) => {
    ctx.save();
    if (name === "sparkles") {
      drawStar(ctx, w * 0.06, h * 0.08, w * 0.075, "#fde047");
      drawStar(ctx, w * 0.93, h * 0.02, w * 0.055, "#fde047");
      drawStar(ctx, w * 0.99, h * 0.24, w * 0.035, "#ffffff");
    } else if (name === "exclaim") {
      ctx.translate(w * 0.86, h * 0.1);
      ctx.rotate(0.22);
      ctx.font = `900 ${Math.round(h * 0.24)}px ${FONT_STACK}`;
      ctx.lineWidth = lw * 1.6;
      ctx.strokeStyle = "#111827";
      ctx.strokeText("!!", 0, 0);
      ctx.fillStyle = "#fde047";
      ctx.fillText("!!", 0, 0);
    } else if (name === "burst") {
      ctx.strokeStyle = "#fde047";
      ctx.lineWidth = lw;
      ctx.lineCap = "round";
      [[0.16, 0.06, -0.9], [0.3, -0.02, -1.2], [0.5, -0.05, -1.57]].forEach(([x, y, a]) => {
        ctx.beginPath();
        ctx.moveTo(w * x, h * y);
        ctx.lineTo(w * x + Math.cos(a) * w * 0.07, h * y + Math.sin(a) * w * 0.07);
        ctx.stroke();
      });
    } else if (name === "tear") {
      drawDrop(ctx, w * 0.645, h * 0.4, w * 0.026, "#7dd3fc");
    } else if (name === "gloom") {
      ctx.strokeStyle = "rgba(148, 163, 184, 0.85)";
      ctx.lineWidth = lw * 0.8;
      ctx.lineCap = "round";
      [0.34, 0.5, 0.66].forEach((x) => {
        ctx.beginPath();
        for (let i = 0; i <= 12; i++) {
          const yy = -h * 0.16 + (h * 0.12 * i) / 12;
          ctx.lineTo(w * x + Math.sin(i * 1.1) * w * 0.012, yy);
        }
        ctx.stroke();
      });
    } else if (name === "ribbon") {
      // 근조 리본 (가슴 왼쪽): 위쪽 고리 + 아래로 엇갈린 두 꼬리
      const cx = w * 0.29;
      const cy = h * 0.66;
      const r = w * 0.06;
      ctx.strokeStyle = "#111111";
      ctx.lineWidth = r * 0.62;
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(cx - r * 0.9, cy + r * 2.4);
      ctx.lineTo(cx, cy + r * 0.55);
      ctx.bezierCurveTo(cx + r * 0.9, cy - r * 0.9, cx + r * 0.7, cy - r * 1.7, cx, cy - r * 1.7);
      ctx.bezierCurveTo(cx - r * 0.7, cy - r * 1.7, cx - r * 0.9, cy - r * 0.9, cx, cy + r * 0.55);
      ctx.lineTo(cx + r * 0.9, cy + r * 2.4);
      ctx.stroke();
    } else if (name === "sweat") {
      drawDrop(ctx, w * 0.83, h * 0.15, w * 0.04, "#7dd3fc");
    } else if (name === "anger") {
      const cx = w * 0.84;
      const cy = h * 0.08;
      const r = w * 0.06;
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = lw * 1.2;
      ctx.lineCap = "round";
      [0, 1, 2, 3].forEach((k) => {
        const a = (Math.PI / 2) * k + Math.PI / 4;
        const px = cx + Math.cos(a) * r * 0.75;
        const py = cy + Math.sin(a) * r * 0.75;
        ctx.beginPath();
        ctx.arc(px, py, r * 0.55, a + Math.PI * 0.75, a + Math.PI * 1.25);
        ctx.stroke();
      });
    } else if (name === "shake") {
      ctx.strokeStyle = "rgba(255,255,255,0.85)";
      ctx.lineWidth = lw;
      ctx.lineCap = "round";
      [[-0.03, 1], [1.03, -1]].forEach(([x, dir]) => {
        [0.3, 0.42].forEach((y) => {
          ctx.beginPath();
          ctx.arc(w * x + dir * w * 0.05, h * y, w * 0.05, dir > 0 ? Math.PI * 0.75 : -Math.PI * 0.25, dir > 0 ? Math.PI * 1.25 : Math.PI * 0.25);
          ctx.stroke();
        });
      });
    } else if (name === "question") {
      const cx = w * 0.72;
      const cy = -h * 0.03;
      const r = w * 0.075;
      ctx.fillStyle = "rgba(255,255,255,0.95)";
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(cx - r * 0.9, cy + r * 1.3, r * 0.22, 0, Math.PI * 2);
      ctx.arc(cx - r * 1.35, cy + r * 1.85, r * 0.13, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#6d28d9";
      ctx.font = `900 ${Math.round(r * 1.35)}px ${FONT_STACK}`;
      ctx.textAlign = "center";
      ctx.fillText("?", cx, cy + r * 0.48);
    }
    ctx.restore();
  });
}

// 말풍선: 꼬리가 anchor(캐릭터 머리 왼쪽)를 가리키고, bounds 안에 들어가게 위치를 잡는다
function drawSpeechBubble(ctx, text, anchorX, anchorY, bounds) {
  const line = String(text || "").trim();
  if (!line) return;
  ctx.save();
  const fit = fitText(ctx, line, 330, 2, 32, 24, 800);
  ctx.font = fit.font;
  const textW = Math.max(...fit.lines.map((l) => ctx.measureText(l).width));
  const bw = textW + 44;
  const bh = fit.lines.length * fit.lineH + 30;
  let bx = anchorX - 26 - bw;
  let by = anchorY - bh / 2 - 10;
  bx = Math.max(bounds.x + 12, bx);
  by = Math.min(Math.max(bounds.y + 12, by), bounds.y + bounds.h - bh - 12);
  if (bx + bw > anchorX - 8 || bh > bounds.h - 24) {
    ctx.restore();
    return; // 공간이 없으면 생략
  }
  ctx.shadowColor = "rgba(0,0,0,0.25)";
  ctx.shadowBlur = 14;
  ctx.fillStyle = "#ffffff";
  drawRoundedRect(ctx, bx, by, bw, bh, 22);
  ctx.fill();
  ctx.shadowBlur = 0;
  const tailY = Math.min(Math.max(anchorY, by + 18), by + bh - 18);
  ctx.beginPath();
  ctx.moveTo(bx + bw - 2, tailY - 12);
  ctx.lineTo(anchorX - 4, tailY + 4);
  ctx.lineTo(bx + bw - 2, tailY + 12);
  ctx.closePath();
  ctx.fill();
  ctx.fillStyle = "#1f2937";
  let ty = by + 15 + fit.size * 0.88;
  fit.lines.forEach((l) => {
    ctx.fillText(l, bx + 22, ty);
    ty += fit.lineH;
  });
  ctx.restore();
}

// 메타아재를 오른쪽 아래 기준으로 그린다 (표정·기울기·효과 포함). clip이 있으면 그 영역 안에만 그린다.
// 반환값: 머리 왼쪽 좌표 {x, y} (말풍선 위치용) 또는 null
function drawMetaChar(ctx, rightX, bottomY, height, clip = null, panel = null) {
  if (!showChar() || height < 90) return null;
  const mood = moodOf(panel);
  const img = state.charImgs[mood.face] || state.charImg;
  const w = Math.round((img.width / img.height) * height);
  ctx.save();
  if (clip) {
    drawRoundedRect(ctx, clip.x, clip.y, clip.w, clip.h, clip.r || 0);
    ctx.clip();
  }
  // 몸 아래쪽 가운데를 축으로 기울인다 (기울어도 잘린 밑단이 보이지 않게 조금 더 내려 그림)
  const sink = (w / 2) * Math.sin((Math.abs(mood.rot) * Math.PI) / 180) + height * 0.04;
  ctx.translate(rightX - w / 2, bottomY + mood.dy + sink);
  ctx.rotate((mood.rot * Math.PI) / 180);
  ctx.translate(-w / 2, -height);
  ctx.shadowColor = "rgba(0,0,0,0.35)";
  ctx.shadowBlur = 18;
  ctx.drawImage(img, 0, 0, w, height);
  ctx.shadowBlur = 0;
  ctx.shadowColor = "transparent";
  drawMoodEffects(ctx, mood.fx, w, height);
  ctx.restore();
  return { x: rightX - w * 0.8, y: bottomY + mood.dy - height * 0.72 };
}

// 사진 표기: 실제 사진(위키미디어 등)은 출처를 반드시 표기하고, AI가 만든 사진엔 "AI 생성 이미지"를 붙인다
function drawAiLabel(ctx, panel, x, y, align = "left") {
  if (!panel.image_data_url) return;
  let text = (panel.image_credit || "").trim();
  if (!text) {
    if (panel.image_source !== "ai") return;
    if (el.chkAiLabel && !el.chkAiLabel.checked) return;
    text = "AI 생성 이미지";
  }
  ctx.save();
  text = fitOneLine(ctx, text, 600, 19, 14, 700);
  const tw = ctx.measureText(text).width;
  const bx = align === "right" ? x - tw - 24 : x;
  drawRoundedRect(ctx, bx, y - 26, tw + 24, 34, 17);
  ctx.fillStyle = "rgba(15,17,26,0.62)";
  ctx.fill();
  ctx.fillStyle = "rgba(255,255,255,0.92)";
  ctx.fillText(text, bx + 12, y - 3);
  ctx.restore();
}

// 실제 인물 사진은 얼굴이 위쪽에 있는 경우가 많아 위쪽 기준으로 자른다
function photoFocus(panel) {
  return panel && panel.image_source === "wikimedia" ? 0.18 : 0.5;
}

function addLog(msg, type = "") {
  const line = document.createElement("div");
  line.className = `log-line ${type}`.trim();
  const time = new Date().toLocaleTimeString("ko-KR", { hour12: false });
  line.textContent = `[${time}] ${msg}`;
  el.logConsole.appendChild(line);
  el.logConsole.scrollTop = el.logConsole.scrollHeight;
}

function defaultLayoutForIndex(idx, total) {
  if (idx === 0) return "cover";
  if (idx === total - 1) return "outro";
  const cycle = ["glass", "editorial", "darkroom"];
  return cycle[(idx - 1) % cycle.length];
}

async function loadConfig() {
  try {
    const res = await fetch("/api/config");
    const cfg = await res.json();
    state.config = cfg;
    el.keywordInput.value = (cfg.default_keywords || []).join(", ");

    el.pillGemini.textContent = cfg.gemini_configured ? "대본: 연결됨" : "대본: 데모";
    el.pillGemini.className = `pill ${cfg.gemini_configured ? "ok" : "demo"}`;

    el.pillImageGen.textContent = cfg.image_gen_configured
      ? `이미지(${cfg.image_gen_provider}): 연결됨`
      : `이미지(${cfg.image_gen_provider}): 미설정`;
    el.pillImageGen.className = `pill ${cfg.image_gen_configured ? "ok" : "demo"}`;

    el.pillHost.textContent = cfg.image_host_configured ? "호스팅: 연결됨" : "호스팅: 미설정";
    el.pillHost.className = `pill ${cfg.image_host_configured ? "ok" : "demo"}`;

    el.pillIg.textContent = cfg.instagram_configured ? "Instagram: 연결됨" : "Instagram: 미설정";
    el.pillIg.className = `pill ${cfg.instagram_configured ? "ok" : "demo"}`;

    if (!cfg.instagram_configured) {
      el.chkDryRun.checked = true;
    }
  } catch (err) {
    addLog(`설정 로드 실패: ${err.message}`, "err");
  }
}

async function loadNews() {
  const kw = encodeURIComponent(el.keywordInput.value.trim());
  el.newsList.innerHTML = `<div class="empty-hint">Google News RSS 수집 중...</div>`;
  try {
    const res = await fetch(`/api/news?keywords=${kw}&limit=3`);
    const data = await res.json();
    el.newsList.innerHTML = "";
    data.items.forEach((item) => {
      const card = document.createElement("div");
      card.className = "news-card";
      card.innerHTML = `
        <div class="news-meta">
          <span class="news-kw">${escapeHtml(item.keyword)}</span>
          <span class="news-src">${escapeHtml(item.source)}</span>
        </div>
        <div class="news-title">${escapeHtml(item.title)}</div>
        <div class="news-cta">클릭해서 ${state.panelCount}장 매거진 카드뉴스 생성 →</div>
      `;
      card.addEventListener("click", () =>
        generateFromNews(item.title, item.summary, item.link || "", item.source || "", item.published || "")
      );
      el.newsList.appendChild(card);
    });
    addLog(`뉴스 ${data.count}건 수집 완료`, "ok");
  } catch (err) {
    el.newsList.innerHTML = `<div class="empty-hint">뉴스를 불러오지 못했습니다.</div>`;
    addLog(`뉴스 수집 실패: ${err.message}`, "err");
  }
}

function escapeHtml(str) {
  return String(str || "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

let generating = false;

async function generateFromNews(title, summary, link = "", source = "", published = "") {
  if (!title.trim()) return;
  if (generating) {
    addLog("이미 생성 중이에요. 끝날 때까지 기다려 주세요 (Gemini가 붐비면 2~3분 걸려요).", "warn");
    return;
  }
  generating = true;
  addLog(`'${title.slice(0, 24)}...' ${state.panelCount}장 생성 시작... (기사 본문·관련 기사 수집 → 원고 작성 → 품질 검사)`);
  el.seriesTitleDisplay.textContent = `기사 본문을 모으고 ${state.panelCount}장 원고를 쓰는 중입니다... (보통 30초~1분, Gemini가 붐비면 다른 모델로 바꿔 가며 최대 2~3분)`;
  el.canvasGrid.innerHTML = `<div class="canvas-placeholder"><img src="/static/assets/meta_ajae_profile.png" class="placeholder-avatar" onerror="this.style.display='none'" /><h3>매거진 카드뉴스 생성 중...</h3><p>뉴스 사진과 5종 레이아웃을 조합하고 있습니다.</p></div>`;

  try {
    const res = await fetch("/api/generate/storyboard", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title,
        summary,
        link,
        source,
        published,
        find_related: Boolean(link),
        panel_count: state.panelCount,
        generate_images: el.chkGenImages.checked,
      }),
    });
    if (!res.ok) {
      const errData = await res.json().catch(() => ({}));
      if (res.status === 422) {
        // 기사 팩트 부족: 부실한 카드를 만들지 않고 멈춤
        el.seriesTitleDisplay.textContent = "기사 본문이 부족해서 멈췄어요. 왼쪽 '기사 본문 직접 붙여넣기'를 이용해 주세요.";
        el.canvasGrid.innerHTML = `<div class="canvas-placeholder"><h3>기사 본문이 부족해요</h3><p>${escapeHtml(errData.detail || "")}</p></div>`;
        el.customTitle.value = title;
        addLog(errData.detail || "기사 팩트 부족", "err");
        return;
      }
      throw new Error(errData.detail || `HTTP ${res.status}`);
    }
    const data = await res.json();
    state.seriesTitle = data.series_title || title.slice(0, 18);
    const rawPanels = data.storyboard || [];
    state.panels = rawPanels.map((p, idx) => ({
      ...p,
      image_source: p.image_source || (p.image_data_url ? "ai" : ""),
      image_credit: p.image_credit || "",
      layout: p.layout || defaultLayoutForIndex(idx, rawPanels.length),
      // 표지에 실제 인물 사진이 들어가면 얼굴을 가리지 않게 제목을 아래로
      text_pos: p.text_pos || (idx === 0 && p.image_source === "wikimedia" ? "bottom" : "middle"),
    }));
    state.selectedIndex = state.panels.length ? 0 : -1;

    const tags = (data.hashtags || []).join(" ");
    el.captionInput.value = `${data.caption || ""}\n\n${tags}`.trim();
    const modelLabel =
      data.mode === "gemini"
        ? `Gemini · ${data.used_model}`
        : data.mode === "gemma"
          ? `⚠️ Gemma · ${data.used_model}`
          : data.mode === "cloudflare"
            ? `⚠️ 대체 모델 · ${data.used_model}`
            : "데모 모드";
    el.seriesTitleDisplay.textContent = `${state.seriesTitle} (${modelLabel})`;

    state.panels.forEach((p) => {
      if (p.image_error) {
        addLog(`#${p.panel_number} 이미지 오류: ${p.image_error}`, "err");
      }
    });

    renderCanvasGrid();
    syncInspector();

    el.btnDownloadAll.disabled = false;
    el.btnPublishIg.disabled = false;
    const chars = data.article_chars || 0;
    const count = data.article_count || 1;
    addLog(`${state.panels.length}장 카드뉴스 생성 완료 (${modelLabel} · 기사 ${count}건, 본문 ${chars}자 반영)`, "ok");
    (data.articles || []).forEach((a, i) => {
      addLog(`  └ 기사 ${i + 1}: ${a.source || "매체 미상"} · ${a.chars}자 · ${(a.title || "").slice(0, 28)}`);
    });
    if (chars < 800) {
      addLog("본문이 짧아요(800자 미만). 내용이 부실하면 기사 본문을 직접 붙여넣어 다시 생성해 보세요.", "warn");
    }
    const realCount = state.panels.filter((p) => p.image_source === "wikimedia").length;
    const aiCount = state.panels.filter((p) => p.image_source === "ai").length;
    if (realCount || aiCount) {
      addLog(`사진: 실제 사진 ${realCount}장(위키미디어, 출처 자동 표기) · AI 사진 ${aiCount}장`, "ok");
    }
    const warnings = data.quality_warnings || [];
    if (warnings.length) {
      addLog(`품질 검사에서 남은 문제 ${warnings.length}건 (카드를 클릭해 직접 고칠 수 있어요):`, "warn");
      warnings.forEach((w) => addLog(`  · ${w}`, "warn"));
    } else if (data.mode === "gemini" || data.mode === "gemma") {
      addLog("품질 검사 통과", "ok");
    }
  } catch (err) {
    const msg = String(err.message || err);
    if (msg.includes("Failed to fetch") || msg.includes("NetworkError")) {
      addLog(
        "스튜디오 서버에 연결이 안 돼요. 검은 창(서버)이 꺼졌거나 오류로 멈췄을 수 있어요. 검은 창의 마지막 메시지를 확인하고, 꺼졌으면 '스튜디오_실행.bat'을 다시 실행해 주세요.",
        "err"
      );
      el.seriesTitleDisplay.textContent = "스튜디오 서버 연결이 끊겼어요 (검은 창 확인)";
    } else {
      addLog(`생성 실패: ${msg}`, "err");
      el.seriesTitleDisplay.textContent = "생성 중 오류가 발생했습니다.";
    }
  } finally {
    generating = false;
  }
}

function layoutLabel(layout) {
  return {
    cover: "표지 · 풀블리드",
    glass: "글래스 플로팅",
    editorial: "라운드 매거진",
    darkroom: "다크 뉴스룸",
    outro: "메타아재 결론",
  }[layout] || layout;
}

function renderCanvasGrid() {
  el.canvasGrid.innerHTML = "";
  state.panels.forEach((panel, idx) => {
    const frame = document.createElement("div");
    frame.className = `card-frame ${idx === state.selectedIndex ? "selected" : ""}`;
    frame.innerHTML = `
      <div class="card-frame-header">
        <strong>#${String(panel.panel_number).padStart(2, "0")} · ${layoutLabel(panel.layout)}</strong>
        <span>1080×1080</span>
      </div>
      <div class="card-preview-wrap">
        <canvas width="1080" height="1080" data-idx="${idx}"></canvas>
      </div>
      <div class="card-frame-footer">${escapeHtml((panel.headline || "").replaceAll("\n", " "))}</div>
    `;
    frame.addEventListener("click", () => {
      state.selectedIndex = idx;
      document.querySelectorAll(".card-frame").forEach((n, i) => {
        n.classList.toggle("selected", i === idx);
      });
      syncInspector();
    });
    el.canvasGrid.appendChild(frame);

    const canvas = frame.querySelector("canvas");
    drawPanelOnCanvas(canvas, panel, idx);
  });
}

function wrapKoreanText(ctx, text, maxWidth) {
  const paragraphs = String(text || "").replaceAll("\\n", "\n").split("\n");
  const lines = [];
  for (const para of paragraphs) {
    const words = para.split(" ");
    let current = "";
    for (const word of words) {
      const test = current ? `${current} ${word}` : word;
      if (ctx.measureText(test).width <= maxWidth) {
        current = test;
      } else {
        if (current) lines.push(current);
        if (ctx.measureText(word).width > maxWidth) {
          let chunk = "";
          for (const ch of word) {
            if (ctx.measureText(chunk + ch).width > maxWidth) {
              lines.push(chunk);
              chunk = ch;
            } else {
              chunk += ch;
            }
          }
          current = chunk;
        } else {
          current = word;
        }
      }
    }
    if (current) lines.push(current);
  }
  return lines;
}

function drawRoundedRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

function drawImageCover(ctx, img, x, y, w, h, radius = 0, focusY = 0.5) {
  ctx.save();
  if (radius > 0) {
    drawRoundedRect(ctx, x, y, w, h, radius);
    ctx.clip();
  }
  const srcRatio = img.width / img.height;
  const dstRatio = w / h;
  let sx = 0, sy = 0, sw = img.width, sh = img.height;
  if (srcRatio > dstRatio) {
    sw = img.height * dstRatio;
    sx = (img.width - sw) / 2;
  } else {
    sh = img.width / dstRatio;
    sy = (img.height - sh) * focusY;
  }
  ctx.drawImage(img, sx, sy, sw, sh, x, y, w, h);
  ctx.restore();
}

function drawCircularAvatar(ctx, x, y, size) {
  if (!state.avatarImg) {
    ctx.save();
    ctx.beginPath();
    ctx.arc(x + size / 2, y + size / 2, size / 2, 0, Math.PI * 2);
    ctx.fillStyle = "#b78bfa";
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.font = `800 ${Math.round(size * 0.42)}px ${FONT_STACK}`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("M", x + size / 2, y + size / 2 + 2);
    ctx.restore();
    return;
  }
  ctx.save();
  ctx.beginPath();
  ctx.arc(x + size / 2, y + size / 2, size / 2, 0, Math.PI * 2);
  ctx.closePath();
  ctx.clip();
  ctx.drawImage(state.avatarImg, x, y, size, size);
  ctx.restore();

  ctx.save();
  ctx.beginPath();
  ctx.arc(x + size / 2, y + size / 2, size / 2, 0, Math.PI * 2);
  ctx.lineWidth = 4;
  ctx.strokeStyle = "rgba(255,255,255,0.9)";
  ctx.stroke();
  ctx.restore();
}

// 원형 프로필 안에 카드 분위기에 맞는 표정의 메타아재를 그린다 (표정 이미지가 없으면 기존 프로필)
function drawMoodAvatar(ctx, x, y, size, panel) {
  const mood = moodOf(panel);
  const img = state.charImgs[mood.face];
  if (!img) {
    drawCircularAvatar(ctx, x, y, size);
    return;
  }
  ctx.save();
  ctx.beginPath();
  ctx.arc(x + size / 2, y + size / 2, size / 2, 0, Math.PI * 2);
  ctx.closePath();
  const bg = ctx.createLinearGradient(x, y, x, y + size);
  bg.addColorStop(0, "#ecd3a6");
  bg.addColorStop(1, "#d9b47e");
  ctx.fillStyle = bg;
  ctx.fill();
  ctx.clip();
  const w = size * 1.05;
  const h = (img.height / img.width) * w;
  ctx.drawImage(img, x + (size - w) / 2, y + size - h + size * 0.08, w, h);
  ctx.restore();
  ctx.save();
  ctx.beginPath();
  ctx.arc(x + size / 2, y + size / 2, size / 2, 0, Math.PI * 2);
  ctx.lineWidth = 4;
  ctx.strokeStyle = "rgba(255,255,255,0.9)";
  ctx.stroke();
  ctx.restore();
}

function drawEditorialFallbackBg(ctx, x, y, w, h, idx, radius = 0) {
  ctx.save();
  if (radius > 0) {
    drawRoundedRect(ctx, x, y, w, h, radius);
    ctx.clip();
  }
  const palettes = [
    ["#141126", "#4c267d"],
    ["#0f1f3a", "#264e86"],
    ["#24142f", "#68305a"],
    ["#0e2832", "#225c64"],
    ["#1f1838", "#553b88"],
  ];
  const [c1, c2] = palettes[idx % palettes.length];
  const grad = ctx.createLinearGradient(x, y, x + w, y + h);
  grad.addColorStop(0, c1);
  grad.addColorStop(1, c2);
  ctx.fillStyle = grad;
  ctx.fillRect(x, y, w, h);
  ctx.restore();
}


function drawHighlightedLine(ctx, text, x, y, baseColor, highlightColor, highlights = []) {
  const words = (highlights || []).filter(Boolean);
  // "A ▸ B" 형식이면 ▸ 앞부분을 강조색으로
  if (text.includes("▸")) {
    const [left, ...rest] = text.split("▸");
    const prefix = `${left.trim()} ▸ `;
    const body = rest.join("▸").trim();
    ctx.fillStyle = highlightColor;
    ctx.fillText(prefix, x, y);
    const pw = ctx.measureText(prefix).width;
    ctx.fillStyle = baseColor;
    ctx.fillText(body, x + pw, y);
    return;
  }
  if (!words.length) {
    ctx.fillStyle = baseColor;
    ctx.fillText(text, x, y);
    return;
  }
  // 강조어가 포함된 구간만 highlightColor로 표시
  let cursorX = x;
  let remaining = text;
  while (remaining.length > 0) {
    let bestIdx = -1;
    let bestWord = "";
    for (const w of words) {
      const idx = remaining.indexOf(w);
      if (idx !== -1 && (bestIdx === -1 || idx < bestIdx)) {
        bestIdx = idx;
        bestWord = w;
      }
    }
    if (bestIdx === -1) {
      ctx.fillStyle = baseColor;
      ctx.fillText(remaining, cursorX, y);
      break;
    }
    if (bestIdx > 0) {
      const before = remaining.slice(0, bestIdx);
      ctx.fillStyle = baseColor;
      ctx.fillText(before, cursorX, y);
      cursorX += ctx.measureText(before).width;
    }
    ctx.fillStyle = highlightColor;
    ctx.fillText(bestWord, cursorX, y);
    cursorX += ctx.measureText(bestWord).width;
    remaining = remaining.slice(bestIdx + bestWord.length);
  }
}

// 텍스트를 maxLines줄 안에 맞춘다: 넘치면 글자 크기를 2px씩 줄이고, 최소 크기에서도 넘치면 말줄임(…)
function fitText(ctx, text, maxWidth, maxLines, fontSize, minSize, weight = 900) {
  let size = fontSize;
  let lines = [];
  for (;;) {
    ctx.font = `${weight} ${size}px ${FONT_STACK}`;
    lines = wrapKoreanText(ctx, text || "", maxWidth);
    if (lines.length <= maxLines || size <= minSize) break;
    size -= 2;
  }
  if (lines.length > maxLines) {
    lines = lines.slice(0, maxLines);
    let last = lines[maxLines - 1];
    while (last.length > 1 && ctx.measureText(`${last}…`).width > maxWidth) last = last.slice(0, -1);
    lines[maxLines - 1] = `${last}…`;
  }
  return { lines, size, lineH: Math.round(size * 1.22), font: `${weight} ${size}px ${FONT_STACK}` };
}

// 한 줄에 안 들어가면 글자 크기를 줄여서 넣는다 (출처·고지 문구용)
function fitOneLine(ctx, text, maxWidth, fontSize, minSize, weight = 700) {
  let size = fontSize;
  for (;;) {
    ctx.font = `${weight} ${size}px ${FONT_STACK}`;
    if (ctx.measureText(text).width <= maxWidth || size <= minSize) break;
    size -= 1;
  }
  let out = text;
  while (out.length > 1 && ctx.measureText(out).width > maxWidth) out = out.slice(0, -2) + "…";
  return out;
}

function wrapPoints(ctx, points, maxWidth, font) {
  ctx.font = font;
  return (Array.isArray(points) ? points : []).slice(0, 3).map((pt) => wrapKoreanText(ctx, pt, maxWidth).slice(0, 3));
}

const BODY_SIZE = 34;
const BODY_LINE_H = 47;

// 1) 표지 · 풀블리드 매거진 커버
function drawCoverLayout(ctx, panel, idx, bgImg) {
  const S = 1080;
  if (bgImg) drawImageCover(ctx, bgImg, 0, 0, S, S, 0, photoFocus(panel));
  else drawEditorialFallbackBg(ctx, 0, 0, S, S, idx);

  const pos = panel.text_pos || "middle";
  const scrim = ctx.createLinearGradient(0, 0, 0, S);
  if (pos === "top") {
    scrim.addColorStop(0, "rgba(10,12,20,0.88)");
    scrim.addColorStop(0.55, "rgba(10,12,20,0.45)");
    scrim.addColorStop(1, "rgba(10,12,20,0.78)");
  } else {
    scrim.addColorStop(0, "rgba(10,12,20,0.42)");
    scrim.addColorStop(0.45, "rgba(10,12,20,0.62)");
    scrim.addColorStop(1, "rgba(10,12,20,0.92)");
  }
  ctx.fillStyle = scrim;
  ctx.fillRect(0, 0, S, S);

  // 상단 미니멀 매거진 헤더
  const cat = (panel.category || "TODAY'S ISSUE").toUpperCase();
  ctx.fillStyle = "#facc15";
  ctx.fillRect(68, 66, 8, 36);
  ctx.font = `800 28px ${FONT_STACK}`;
  ctx.fillText(cat, 92, 95);

  ctx.fillStyle = "rgba(255,255,255,0.82)";
  ctx.font = `600 25px ${FONT_STACK}`;
  ctx.textAlign = "right";
  ctx.fillText("@metamon.zip", S - 68, 95);
  ctx.textAlign = "left";

  // 메타아재 캐릭터: 오른쪽 아래, 하단 구분선 위에 선 모습
  const coverChar = showChar();
  if (coverChar) drawMetaChar(ctx, S - 40, S - 143, 290, { x: 0, y: 0, w: S, h: S - 143, r: 0 }, panel);
  drawAiLabel(ctx, panel, S - 68, 140, "right");

  // 제목(최대 3줄) + 부제(최대 2줄)를 먼저 재고, 하단 바와 겹치지 않게 위치를 잡는다
  const textW = coverChar ? S - 140 - 270 : S - 140;
  const title = fitText(ctx, panel.headline || state.seriesTitle, textW, 3, 86, 62);
  const titleLineH = Math.round(title.size * 1.26);
  const sub = (panel.sub_headline || "").trim();
  const subFit = sub ? fitText(ctx, sub, textW, 2, 36, 28, 600) : null;
  const blockH = title.lines.length * titleLineH + (subFit ? 24 + subFit.lines.length * subFit.lineH : 0);
  const footerTop = S - 160;
  let baseY = pos === "top" ? 245 : pos === "bottom" ? footerTop - blockH + title.size * 0.4 : 420;
  baseY = Math.min(baseY, footerTop - blockH + title.size * 0.4);

  ctx.font = title.font;
  title.lines.forEach((line, i) => {
    // 마지막 줄에 형광 밑줄 하이라이트
    if (i === title.lines.length - 1) {
      const tw = ctx.measureText(line).width;
      ctx.fillStyle = "rgba(250, 204, 21, 0.28)";
      drawRoundedRect(ctx, 64, baseY - Math.round(title.size * 0.26), Math.min(tw + 24, textW + 12), Math.round(title.size * 0.37), 8);
      ctx.fill();
      ctx.fillStyle = "#fde047";
    } else {
      ctx.fillStyle = "#ffffff";
    }
    ctx.fillText(line, 68, baseY);
    baseY += titleLineH;
  });

  if (subFit) {
    ctx.fillStyle = "rgba(241,245,249,0.94)";
    ctx.font = subFit.font;
    let sy = baseY - titleLineH + title.size * 0.3 + 24 + subFit.size;
    subFit.lines.forEach((line) => {
      ctx.fillText(line, 70, sy);
      sy += subFit.lineH;
    });
  }

  // 하단 슬림 메타아재 바
  ctx.strokeStyle = "rgba(255,255,255,0.22)";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(68, S - 142);
  ctx.lineTo(S - 68, S - 142);
  ctx.stroke();

  drawCircularAvatar(ctx, 68, S - 122, 68);
  ctx.fillStyle = "#ffffff";
  ctx.font = `700 26px ${FONT_STACK}`;
  ctx.fillText("메타아재 1분 브리핑", 154, S - 92);
  ctx.fillStyle = "#cbd5e1";
  ctx.font = `500 22px ${FONT_STACK}`;
  const footerNote = (panel.ajae_comment || `핵심만 ${state.panels.length || 5}장으로 정리`).slice(0, 30);
  ctx.fillText(footerNote, 154, S - 60);

  ctx.fillStyle = "#facc15";
  ctx.font = `800 26px ${FONT_STACK}`;
  ctx.textAlign = "right";
  ctx.fillText("SWIPE →", S - 68, S - 78);
  ctx.textAlign = "left";
}

// 2) 글래스 플로팅 오버레이 (풀블리드 사진 + 반투명 다크 글래스 카드)
function drawGlassLayout(ctx, panel, idx, bgImg) {
  const S = 1080;
  if (bgImg) drawImageCover(ctx, bgImg, 0, 0, S, S, 0, photoFocus(panel));
  else drawEditorialFallbackBg(ctx, 0, 0, S, S, idx);

  ctx.fillStyle = "rgba(10, 12, 20, 0.35)";
  ctx.fillRect(0, 0, S, S);

  // 상단 단계 + 진행률
  ctx.fillStyle = "rgba(255,255,255,0.9)";
  ctx.font = `800 26px ${FONT_STACK}`;
  ctx.fillText(panel.stage || `0${idx} 핵심 요약`, 64, 84);
  ctx.textAlign = "right";
  ctx.fillText(`${panel.panel_number} / ${state.panels.length}`, S - 64, 84);
  ctx.textAlign = "left";

  // 내용을 먼저 재서 카드 높이를 정한다
  const title = fitText(ctx, panel.headline || "", S - 192, 2, 54, 42);
  const ptFont = `500 ${BODY_SIZE}px ${FONT_STACK}`;
  const wrapped = wrapPoints(ctx, panel.points, S - 270, ptFont);
  const ptsH = wrapped.reduce((acc, w) => acc + w.length * BODY_LINE_H + 24, 0);
  const comment = (panel.ajae_comment || "").trim();
  const contentH = 40 + title.size + (title.lines.length - 1) * title.lineH + 66 + ptsH + (comment ? 110 : 0) + 24;
  const cardH = Math.min(Math.max(contentH, 440), S - 170);

  const pos = panel.text_pos || "middle";
  const cardY = pos === "top" ? 122 : pos === "bottom" ? S - cardH - 56 : Math.max(122, Math.round((S - cardH) / 2 + 30));

  // 메타아재: 카드 위로 고개를 내민 모습 (카드가 몸 아래쪽을 가림)
  const head = drawMetaChar(ctx, S - 70, cardY + 34, Math.min(240, cardY + 34 - 108), null, panel);
  drawAiLabel(ctx, panel, 64, S - 18);

  drawRoundedRect(ctx, 56, cardY, S - 112, cardH, 32);
  ctx.fillStyle = "rgba(15, 20, 34, 0.86)";
  ctx.fill();
  ctx.lineWidth = 2;
  ctx.strokeStyle = "rgba(255, 255, 255, 0.18)";
  ctx.stroke();

  // 소제목
  ctx.fillStyle = "#fde047";
  ctx.font = title.font;
  let y = cardY + 40 + title.size;
  title.lines.forEach((line, i) => {
    ctx.fillText(line, 96, y);
    if (i < title.lines.length - 1) y += title.lineH;
  });

  // 요약 포인트
  y += 66;
  wrapped.forEach((lines, i) => {
    ctx.fillStyle = "#a78bfa";
    ctx.font = `800 28px ${FONT_STACK}`;
    ctx.fillText(`0${i + 1}`, 96, y);
    ctx.font = ptFont;
    lines.forEach((line) => {
      drawHighlightedLine(ctx, line, 156, y, "#f8fafc", "#fde047", panel.highlight);
      y += BODY_LINE_H;
    });
    y += 24;
  });

  // 메타아재 말풍선 (카드 위 빈 공간)
  if (head) drawSpeechBubble(ctx, panel.ajae_line, head.x, head.y, { x: 40, y: 104, w: S - 80, h: cardY - 112 });

  // 카드 내부 하단 메타아재 코멘트
  if (comment) {
    drawCircularAvatar(ctx, 96, cardY + cardH - 96, 62);
    ctx.fillStyle = "#c4b5fd";
    ctx.font = `700 22px ${FONT_STACK}`;
    ctx.fillText("메타아재 코멘트", 176, cardY + cardH - 72);
    ctx.fillStyle = "#ffffff";
    ctx.font = `600 27px ${FONT_STACK}`;
    ctx.fillText(fitOneLine(ctx, comment, S - 290, 27, 22, 600), 176, cardY + cardH - 38);
  }
}

// 3) 라운드 포토 매거진 (크림지 + 둥근 사진 + 타이포그래피 중심)
function drawEditorialLayout(ctx, panel, idx, bgImg) {
  const S = 1080;
  ctx.fillStyle = "#faf6ee";
  ctx.fillRect(0, 0, S, S);

  // 상단 헤더 라인
  ctx.fillStyle = "#6d28d9";
  ctx.font = `800 25px ${FONT_STACK}`;
  ctx.fillText(panel.stage || `0${idx} KEY POINT`, 64, 78);
  ctx.fillStyle = "#64748b";
  ctx.font = `700 24px ${FONT_STACK}`;
  ctx.textAlign = "right";
  ctx.fillText(`@metamon.zip · ${panel.panel_number}/${state.panels.length}`, S - 64, 78);
  ctx.textAlign = "left";

  // 내용 높이를 재고, 남는 공간만큼 사진 높이를 정한다 (180~420px)
  const title = fitText(ctx, panel.headline || "", S - 136, 2, 52, 40);
  const ptFont = `600 ${BODY_SIZE}px ${FONT_STACK}`;
  const wrapped = wrapPoints(ctx, panel.points, S - 176, ptFont);
  const ptsH = wrapped.reduce((acc, w) => acc + w.length * BODY_LINE_H + 16, 0);
  const comment = (panel.ajae_comment || "").trim();
  const textH = title.size + (title.lines.length - 1) * title.lineH + 24 + 6 + 64 + ptsH;
  const commentH = comment ? 30 + 86 : 0;
  const top = 108;
  const bottom = S - 44;
  const imgH = Math.max(180, Math.min(420, bottom - top - 40 - textH - commentH));

  const pos = panel.text_pos || "middle";
  const textFirst = pos === "top";
  const imgY = textFirst ? top + textH + 36 : top;
  let y = textFirst ? top + 20 + title.size : top + imgH + 40 + title.size;

  if (bgImg) drawImageCover(ctx, bgImg, 64, imgY, S - 128, imgH, 28, photoFocus(panel));
  else drawEditorialFallbackBg(ctx, 64, imgY, S - 128, imgH, idx, 28);
  const photo = { x: 64, y: imgY, w: S - 128, h: imgH, r: 28 };
  const head = drawMetaChar(ctx, S - 64 - 18, imgY + imgH, Math.round(imgH * 0.84), photo, panel);
  if (head) drawSpeechBubble(ctx, panel.ajae_line, head.x, head.y, photo);
  drawAiLabel(ctx, panel, 84, imgY + imgH - 16);

  // 소제목
  ctx.fillStyle = "#111827";
  ctx.font = title.font;
  title.lines.forEach((line, i) => {
    ctx.fillText(line, 68, y);
    if (i < title.lines.length - 1) y += title.lineH;
  });

  // 얇은 구분선
  ctx.fillStyle = "#8b5cf6";
  ctx.fillRect(68, y + 24, 96, 6);

  // 요약 포인트
  y += 24 + 6 + 64;
  wrapped.forEach((lines) => {
    ctx.fillStyle = "#7c3aed";
    ctx.beginPath();
    ctx.arc(80, y - 11, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.font = ptFont;
    lines.forEach((line) => {
      drawHighlightedLine(ctx, line, 104, y, "#1f2937", "#6d28d9", panel.highlight);
      y += BODY_LINE_H;
    });
    y += 16;
  });

  // 하단 메타아재 바
  if (comment) {
    const barY = S - 134;
    drawRoundedRect(ctx, 64, barY, S - 128, 86, 22);
    ctx.fillStyle = "#ede9fe";
    ctx.fill();
    drawCircularAvatar(ctx, 78, barY + 11, 64);
    ctx.fillStyle = "#4c1d95";
    ctx.font = `700 27px ${FONT_STACK}`;
    ctx.fillText(fitOneLine(ctx, comment, S - 260, 27, 22), 160, barY + 52);
  }
}

// 4) 다크 뉴스룸 (다크 톤 + 포인트 박스)
function drawDarkroomLayout(ctx, panel, idx, bgImg) {
  const S = 1080;
  ctx.fillStyle = "#0f111a";
  ctx.fillRect(0, 0, S, S);

  // 내용 높이를 먼저 재고 상단 배너 사진 높이를 정한다 (150~340px)
  const title = fitText(ctx, panel.headline || "", S - 128, 2, 56, 42);
  const ptFont = `600 ${BODY_SIZE - 1}px ${FONT_STACK}`;
  const wrapped = wrapPoints(ctx, panel.points, S - 196, ptFont);
  const lineH = BODY_LINE_H - 2;
  const boxHs = wrapped.map((lines) => 44 + lines.length * lineH);
  const boxesH = boxHs.reduce((a, b) => a + b + 16, 0);
  const textH = 62 + title.size + (title.lines.length - 1) * title.lineH + 34 + boxesH;
  const footerTop = S - 140;
  const imgH = Math.max(150, Math.min(340, footerTop - 56 - textH));

  if (bgImg) drawImageCover(ctx, bgImg, 56, 56, S - 112, imgH, 24, photoFocus(panel));
  else drawEditorialFallbackBg(ctx, 56, 56, S - 112, imgH, idx, 24);
  const head = drawMetaChar(ctx, S - 56 - 18, 56 + imgH, Math.round(imgH * 0.88), { x: 56, y: 56, w: S - 112, h: imgH, r: 24 }, panel);
  drawAiLabel(ctx, panel, 76, 56 + imgH - 16);

  ctx.font = `800 24px ${FONT_STACK}`;
  const stageText = panel.stage || `0${idx} INSIGHT`;
  const pillW = Math.min(S - 200, ctx.measureText(stageText).width + 48);
  drawRoundedRect(ctx, 80, 80, pillW, 48, 24);
  ctx.fillStyle = "rgba(15, 17, 26, 0.85)";
  ctx.fill();
  ctx.fillStyle = "#34d399";
  ctx.fillText(stageText, 104, 112);
  if (head) drawSpeechBubble(ctx, panel.ajae_line, head.x, head.y, { x: 56, y: 138, w: S - 112, h: imgH - 82 });

  // 제목
  ctx.fillStyle = "#ffffff";
  ctx.font = title.font;
  let y = 56 + imgH + 62 + title.size * 0.85;
  title.lines.forEach((line, i) => {
    ctx.fillText(line, 64, y);
    if (i < title.lines.length - 1) y += title.lineH;
  });

  // 포인트 박스
  y += 34;
  wrapped.forEach((lines, i) => {
    const boxH = boxHs[i];
    drawRoundedRect(ctx, 64, y, S - 128, boxH, 20);
    ctx.fillStyle = "#191d2b";
    ctx.fill();
    ctx.fillStyle = i === 0 ? "#34d399" : "#8b5cf6";
    ctx.fillRect(64, y + 18, 8, boxH - 36);
    ctx.font = ptFont;
    lines.forEach((line, li) => {
      drawHighlightedLine(ctx, line, 96, y + 22 + (BODY_SIZE - 1) * 0.85 + li * lineH, "#f1f5f9", "#34d399", panel.highlight);
    });
    y += boxH + 16;
  });

  // 하단 메타아재 코멘트
  drawCircularAvatar(ctx, 64, S - 124, 68);
  ctx.fillStyle = "#94a3b8";
  ctx.font = `700 21px ${FONT_STACK}`;
  ctx.fillText("메타아재 · @metamon.zip", 150, S - 96);
  const comment = (panel.ajae_comment || "").trim();
  if (comment) {
    ctx.fillStyle = "#fde047";
    ctx.fillText(fitOneLine(ctx, comment, S - 220, 28, 22), 150, S - 62);
  }
}

// 5) 결론 · 메타아재 프로필 중심 아웃트로
function drawOutroLayout(ctx, panel, idx, bgImg) {
  const S = 1080;
  ctx.fillStyle = "#f5efe4";
  ctx.fillRect(0, 0, S, S);

  // 상단 얇은 보라 라인
  ctx.fillStyle = "#7c3aed";
  ctx.fillRect(0, 0, S, 16);

  // 먼저 모든 요소의 높이를 잰다
  const title = fitText(ctx, panel.headline || "오늘의 한 줄 결론", S - 160, 2, 56, 42);
  const ptFont = `600 ${BODY_SIZE - 2}px ${FONT_STACK}`;
  const wrapped = wrapPoints(ctx, panel.points, S - 250, ptFont);
  const ptLineH = BODY_LINE_H - 3;
  const ptsH = wrapped.reduce((acc, w) => acc + w.length * ptLineH + 16, 0) - 16;
  const comment = (panel.ajae_comment || "").trim();
  const commentFit = comment ? fitText(ctx, `"${comment}"`, S - 200, 2, 32, 26, 800) : null;
  const commentH = commentFit ? 44 + commentFit.lines.length * commentFit.lineH : 0;
  const disclaimer = (panel.disclaimer || "").trim();
  const footerTop = disclaimer ? S - 104 : S - 80;

  const layoutFor = (avatar, offset = 0) => {
    const labelY = 40 + offset + avatar + 46;
    const titleY = labelY + 22 + title.size;
    const lastTitleY = titleY + (title.lines.length - 1) * title.lineH;
    const boxTop = lastTitleY + 34;
    const boxH = 56 + ptsH - ptLineH + 38;
    const commentTop = boxTop + boxH + 24;
    const end = commentTop + commentH;
    return { avatar, offset, labelY, titleY, boxTop, boxH, commentTop, end };
  };
  let L = layoutFor(200);
  if (L.end > footerTop - 12) {
    L = layoutFor(Math.max(96, 200 - (L.end - (footerTop - 12))));
  } else {
    // 남는 공간이 있으면 전체를 살짝 아래로 내려 가운데 쪽으로 맞춘다
    L = layoutFor(200, Math.min(70, Math.floor((footerTop - 12 - L.end) / 2)));
  }

  drawMoodAvatar(ctx, (S - L.avatar) / 2, 40 + L.offset, L.avatar, panel);

  ctx.fillStyle = "#6d28d9";
  ctx.font = `800 26px ${FONT_STACK}`;
  ctx.textAlign = "center";
  ctx.fillText("메타아재의 최종 정리 · @metamon.zip", S / 2, L.labelY);

  ctx.fillStyle = "#111827";
  ctx.font = title.font;
  let ty = L.titleY;
  title.lines.forEach((line) => {
    ctx.fillText(line, S / 2, ty);
    ty += title.lineH;
  });
  ctx.textAlign = "left";

  // 핵심 요약 카드
  drawRoundedRect(ctx, 68, L.boxTop, S - 136, L.boxH, 28);
  ctx.fillStyle = "#ffffff";
  ctx.fill();
  ctx.lineWidth = 2;
  ctx.strokeStyle = "#e2d9c8";
  ctx.stroke();

  let y = L.boxTop + 56;
  wrapped.forEach((lines) => {
    ctx.fillStyle = "#7c3aed";
    ctx.font = `900 30px ${FONT_STACK}`;
    ctx.fillText("✓", 108, y);
    ctx.font = ptFont;
    lines.forEach((line) => {
      drawHighlightedLine(ctx, line, 150, y, "#1f2937", "#6d28d9", panel.highlight);
      y += ptLineH;
    });
    y += 16;
  });

  // 메타아재 한 줄 평 박스
  if (commentFit) {
    drawRoundedRect(ctx, 68, L.commentTop, S - 136, commentH, 24);
    ctx.fillStyle = "#7c3aed";
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.font = commentFit.font;
    ctx.textAlign = "center";
    let cy = L.commentTop + 22 + commentFit.size * 0.9;
    commentFit.lines.forEach((line) => {
      ctx.fillText(line, S / 2, cy);
      cy += commentFit.lineH;
    });
    ctx.textAlign = "left";
  }

  // 출처 + 고지 문구 (폭에 맞게 자동 축소)
  ctx.fillStyle = "#64748b";
  ctx.textAlign = "center";
  const footerTxt = panel.sources
    ? `출처: ${panel.sources}  ·  @metamon.zip`
    : "저장해 두고 필요할 때 다시 꺼내 보세요  ·  @metamon.zip";
  const footerY = disclaimer ? S - 66 : S - 46;
  ctx.fillText(fitOneLine(ctx, footerTxt, S - 136, 24, 18), S / 2, footerY);
  if (disclaimer) {
    ctx.fillStyle = "#94a3b8";
    ctx.fillText(fitOneLine(ctx, `※ ${disclaimer}`, S - 136, 20, 16, 600), S / 2, S - 32);
  }
  ctx.textAlign = "left";
}

function drawPanelOnCanvas(canvas, panel, idx) {
  const ctx = canvas.getContext("2d");
  const layout = panel.layout || defaultLayoutForIndex(idx, state.panels.length);

  const render = (bgImg) => {
    if (layout === "cover") drawCoverLayout(ctx, panel, idx, bgImg);
    else if (layout === "glass") drawGlassLayout(ctx, panel, idx, bgImg);
    else if (layout === "darkroom") drawDarkroomLayout(ctx, panel, idx, bgImg);
    else if (layout === "outro") drawOutroLayout(ctx, panel, idx, bgImg);
    else drawEditorialLayout(ctx, panel, idx, bgImg);
  };

  if (panel.image_data_url) {
    const img = new Image();
    img.onload = () => render(img);
    img.src = panel.image_data_url;
  } else {
    render(null);
  }
}

function redrawSelectedPanel() {
  if (state.selectedIndex < 0) return;
  const canvas = el.canvasGrid.querySelector(`canvas[data-idx="${state.selectedIndex}"]`);
  if (canvas) {
    drawPanelOnCanvas(canvas, state.panels[state.selectedIndex], state.selectedIndex);
  }
}

function syncInspector() {
  const hasSelection = state.selectedIndex >= 0 && state.panels[state.selectedIndex];
  const disabled = !hasSelection;
  el.editLayout.disabled = disabled;
  el.editTextPos.disabled = disabled;
  el.editStage.disabled = disabled;
  el.editHeadline.disabled = disabled;
  el.editPoints.disabled = disabled;
  el.editAjaeComment.disabled = disabled;
  el.editSources.disabled = disabled;
  el.editDisclaimer.disabled = disabled;
  el.editMood.disabled = disabled;
  el.editSubject.disabled = disabled;
  el.editSubjectEn.disabled = disabled;
  el.editCredit.disabled = disabled;
  el.btnFindPhoto.disabled = disabled;
  el.editAjaeLine.disabled = disabled;
  el.editPrompt.disabled = disabled;
  el.btnRegenImage.disabled = disabled;
  el.filePanelImage.disabled = disabled;

  if (!hasSelection) {
    el.selectedPanelTag.textContent = "없음";
    return;
  }
  const p = state.panels[state.selectedIndex];
  const isCover = p.layout === "cover";

  el.selectedPanelTag.textContent = `#${p.panel_number} · ${layoutLabel(p.layout)}`;
  el.editLayout.value = p.layout || "editorial";
  el.editTextPos.value = p.text_pos || "middle";
  el.editStage.value = isCover ? p.category || "" : p.stage || "";
  el.editHeadline.value = (p.headline || "").replaceAll("\\n", "\n");
  el.lblPointsOrSub.textContent = isCover
    ? "표지 서브 후킹 문장 (1줄)"
    : "핵심 요약 (한 줄에 1항목, 3줄 · 각 15~28자)";
  el.editPoints.value = isCover
    ? p.sub_headline || ""
    : (p.points || []).join("\n");
  el.editAjaeComment.value = p.ajae_comment || "";
  el.editSources.value = p.sources || "";
  el.editDisclaimer.value = p.disclaimer || "";
  el.editMood.value = AJAE_MOODS[p.ajae_mood] ? p.ajae_mood : "smile";
  el.editSubject.value = p.image_subject || "";
  el.editSubjectEn.value = p.image_subject_en || "";
  el.editCredit.value = p.image_credit || "";
  el.editAjaeLine.value = p.ajae_line || "";
  el.editPrompt.value = p.image_prompt || "";
}

function collectRenderedBase64List() {
  const canvases = Array.from(el.canvasGrid.querySelectorAll("canvas"));
  return canvases.map((c) => c.toDataURL("image/png"));
}

// Event Bindings
document.querySelectorAll(".seg-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".seg-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.panelCount = Number(btn.dataset.panels);
    const label = state.panelCount === 5 ? "5장(표지1+요약4)" : `${state.panelCount}장`;
    el.btnGenerateCustom.textContent = `이 주제로 ${label} 생성`;
    document.querySelectorAll(".news-cta").forEach((cta) => {
      cta.textContent = `클릭해서 ${state.panelCount}장 매거진 카드뉴스 생성 →`;
    });
  });
});

el.btnRefreshNews.addEventListener("click", loadNews);
[el.chkMetaChar, el.chkAiLabel].forEach((chk) => {
  if (chk) chk.addEventListener("change", () => state.panels.length && renderCanvasGrid());
});
el.btnSearchNews.addEventListener("click", loadNews);

el.btnGenerateCustom.addEventListener("click", () => {
  const title = el.customTitle.value.trim();
  if (!title) {
    addLog("직접 주제를 입력해 주세요.", "err");
    return;
  }
  const body = el.customSummary.value.trim();
  if (body.length < 300) {
    addLog("붙여넣은 본문이 300자 미만이에요. 기사 본문 전체를 넣어야 내용이 알찬 카드가 나와요.", "warn");
  }
  generateFromNews(title, body || title);
});

el.editLayout.addEventListener("change", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].layout = el.editLayout.value;
  syncInspector();
  renderCanvasGrid();
});

el.editTextPos.addEventListener("change", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].text_pos = el.editTextPos.value;
  redrawSelectedPanel();
});

el.editStage.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  const p = state.panels[state.selectedIndex];
  if (p.layout === "cover") p.category = el.editStage.value;
  else p.stage = el.editStage.value;
  redrawSelectedPanel();
});

el.editHeadline.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].headline = el.editHeadline.value;
  redrawSelectedPanel();
});

el.editPoints.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  const p = state.panels[state.selectedIndex];
  if (p.layout === "cover") {
    p.sub_headline = el.editPoints.value;
  } else {
    p.points = el.editPoints.value
      .split("\n")
      .map((s) => s.trim())
      .filter(Boolean);
  }
  redrawSelectedPanel();
});

el.editAjaeComment.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].ajae_comment = el.editAjaeComment.value;
  state.panels[state.selectedIndex].comment = el.editAjaeComment.value;
  redrawSelectedPanel();
});

el.editSources.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].sources = el.editSources.value;
  redrawSelectedPanel();
});

el.editSubject.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].image_subject = el.editSubject.value;
});

el.editSubjectEn.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].image_subject_en = el.editSubjectEn.value;
});

el.editCredit.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].image_credit = el.editCredit.value;
  redrawSelectedPanel();
});

// 실제 사진 찾기: 위키미디어 공용에서 자유 라이선스 사진을 찾아 넣고, 출처를 카드·캡션에 표기
el.btnFindPhoto.addEventListener("click", async () => {
  if (state.selectedIndex < 0) return;
  const p = state.panels[state.selectedIndex];
  const subject = (p.image_subject || "").trim();
  if (!subject) {
    addLog("'사진 인물·대상'에 이름을 먼저 적어 주세요. (예: 워런 버핏)", "err");
    return;
  }
  el.btnFindPhoto.disabled = true;
  addLog(`#${p.panel_number} '${subject}' 실제 사진 찾는 중...`);
  try {
    const res = await fetch("/api/find-photo", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ subject, subject_en: p.image_subject_en || "" }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
    p.image_data_url = data.image_data_url;
    p.image_source = "wikimedia";
    p.image_credit = data.credit;
    el.editCredit.value = data.credit;
    const line = `📷 ${data.credit}`;
    if (!el.captionInput.value.includes(line)) el.captionInput.value = `${el.captionInput.value.trim()}\n${line}`;
    redrawSelectedPanel();
    addLog(`#${p.panel_number} 실제 사진 적용 (${data.credit})`, "ok");
  } catch (err) {
    addLog(`사진 찾기 실패: ${err.message}`, "err");
  } finally {
    el.btnFindPhoto.disabled = false;
  }
});

el.editMood.addEventListener("change", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].ajae_mood = el.editMood.value;
  redrawSelectedPanel();
});

el.editAjaeLine.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].ajae_line = el.editAjaeLine.value;
  redrawSelectedPanel();
});

el.editDisclaimer.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].disclaimer = el.editDisclaimer.value;
  redrawSelectedPanel();
});

el.editPrompt.addEventListener("input", () => {
  if (state.selectedIndex < 0) return;
  state.panels[state.selectedIndex].image_prompt = el.editPrompt.value;
});

el.btnRegenImage.addEventListener("click", async () => {
  if (state.selectedIndex < 0) return;
  const p = state.panels[state.selectedIndex];
  addLog(`#${p.panel_number} 카드 AI 뉴스 사진 생성 중...`);
  el.btnRegenImage.disabled = true;
  try {
    const res = await fetch("/api/generate/panel-image", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image_prompt: p.image_prompt }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
    if (data.image_data_url) {
      p.image_data_url = data.image_data_url;
      p.image_source = "ai";
      p.image_credit = "";
      el.editCredit.value = "";
      redrawSelectedPanel();
      addLog(`#${p.panel_number} 카드 뉴스 사진 교체 완료`, "ok");
    } else {
      addLog("Cloudflare Workers AI 키(.env)가 설정되지 않아 기본 배경을 유지합니다.", "err");
    }
  } catch (err) {
    addLog(`이미지 생성 실패: ${err.message}`, "err");
  } finally {
    el.btnRegenImage.disabled = false;
  }
});

el.filePanelImage.addEventListener("change", (e) => {
  const file = e.target.files?.[0];
  if (!file || state.selectedIndex < 0) return;
  const reader = new FileReader();
  reader.onload = () => {
    state.panels[state.selectedIndex].image_data_url = reader.result;
    state.panels[state.selectedIndex].image_source = "upload";
    state.panels[state.selectedIndex].image_credit = "";
    el.editCredit.value = "";
    addLog("내 사진을 넣었어요. 직접 찍은 사진이 아니면 '사진 출처 표기'에 출처를 적어 주세요.", "warn");
    redrawSelectedPanel();
    addLog(`#${state.panels[state.selectedIndex].panel_number} 카드에 내 사진 적용`, "ok");
  };
  reader.readAsDataURL(file);
});

el.btnDownloadAll.addEventListener("click", () => {
  const images = collectRenderedBase64List();
  images.forEach((dataUrl, i) => {
    const a = document.createElement("a");
    a.href = dataUrl;
    a.download = `meta_ajae_card_${String(i + 1).padStart(2, "0")}.png`;
    a.click();
  });
  addLog(`${images.length}장 PNG 다운로드 완료`, "ok");
});

document.getElementById("btnCheckIg").addEventListener("click", async () => {
  addLog("인스타 연결 확인 중...");
  try {
    const res = await fetch("/api/instagram/check");
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
    addLog(
      `인스타 연결 OK · @${data.username || "(아이디 확인 불가)"} · 계정 ID ${data.ig_user_id} · ${data.token_type} · ${data.api_base}`,
      "ok"
    );
  } catch (err) {
    addLog(err.message, "err");
  }
});

el.btnPublishIg.addEventListener("click", async () => {
  const images = collectRenderedBase64List();
  if (images.length < 2) return;
  const dryRun = el.chkDryRun.checked;
  el.btnPublishIg.disabled = true;
  addLog(dryRun ? "로컬 테스트 저장 중..." : `인스타그램 캐러셀(${images.length}장) 업로드 시작...`);

  try {
    const res = await fetch("/api/publish/instagram", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        images_base64: images,
        caption: el.captionInput.value.trim(),
        alt_texts: state.panels.map((p) => `${state.seriesTitle} - ${p.headline || ""}`),
        dry_run: dryRun,
      }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
    addLog(data.message || "완료!", "ok");
  } catch (err) {
    addLog(`업로드 실패: ${err.message}`, "err");
  } finally {
    el.btnPublishIg.disabled = false;
  }
});

// Init
(async function init() {
  await loadConfig();
  await loadNews();
})();
