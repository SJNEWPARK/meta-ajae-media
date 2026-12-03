@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ==================================================
echo   메타아재 카드뉴스 스튜디오를 시작합니다...
echo ==================================================

if not exist ".venv\Scripts\python.exe" (
    echo [안내] 가상환경을 처음 생성하는 중입니다...
    python -m venv .venv
    call .venv\Scripts\activate.bat
    pip install -r requirements.txt
) else (
    call .venv\Scripts\activate.bat
)

if not exist ".env" (
    copy .env.example .env >nul
)

echo [안내] 2초 뒤 브라우저(http://127.0.0.1:8000)가 자동으로 열립니다.
echo [안내] 사용이 끝나면 이 검은 창을 닫으시면 됩니다.
start "" /min cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:8000"

echo [안내] 이 검은 창에 진행 상황과 오류가 표시됩니다. 생성 중에는 창을 닫지 마세요.
python -m uvicorn app:app --port 8000
pause
