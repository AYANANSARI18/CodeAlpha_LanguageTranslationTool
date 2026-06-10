@echo off
echo =============================================
echo   LinguaAI - Language Translation Tool
echo   CodeAlpha AI Internship - Task 1
echo   By: Ayan Ansari
echo =============================================
echo.
echo [1/2] Installing libraries...
pip install -r requirements.txt
echo.
echo [2/2] Starting server...
echo.
echo  Open your browser and visit:
echo  ----------------------------
echo        http://localhost:5000
echo  ----------------------------
echo.
echo  Press Ctrl+C to stop.
echo.
python app.py
pause
