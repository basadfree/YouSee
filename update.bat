@echo off
REM YouSee Update Script
REM סקריפט עדכון YouSee

echo.
echo 🔄 YouSee - Update Script
echo ==========================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo שגיאה: Git לא מותקן!
    echo אנא התקן Git מ: https://git-scm.com
    pause
    exit /b 1
)

echo 📡 בדיקת עדכונים...
git fetch origin

REM Check if there are updates
for /f %%i in ('git rev-parse HEAD') do set current=%%i
for /f %%i in ('git rev-parse origin/main') do set remote=%%i

if not "%current%"=="%remote%" (
    echo.
    echo ✓ עדכונים זמינים!
    echo.
    set /p choice="האם להוריד את העדכונים? (Y/N): "
    
    if /i "!choice!"=="Y" (
        echo.
        echo 📥 הורדת עדכונים...
        git pull origin main
        
        echo.
        echo ⚙️  עדכון תלויות...
        pip install -r requirements.txt --upgrade
        
        echo.
        echo ✅ היישום עודכן בהצלחה!
    )
) else (
    echo ✓ כבר בגרסה העדכנית!
)

echo.
pause
