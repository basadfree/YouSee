@echo off
REM YouSee Installer - התקנה מושלמת לשולחן העבודה
REM =====================================================

setlocal enabledelayedexpansion

echo.
echo ========================================
echo    YouSee - YouTube Downloader
echo    Installer v1.0
echo ========================================
echo.

REM Get the current directory
set INSTALL_DIR=%CD%

REM Check if Python is installed
echo [1/4] בדיקת Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo שגיאה: Python לא מותקן!
    echo אנא הורדו Python מ: https://www.python.org
    echo בזמן ההתקנה, ודא שבחרת "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

echo ✓ Python קיים

REM Install yt-dlp
echo [2/4] התקנת תלויות...
python -c "import yt_dlp" >nul 2>&1
if errorlevel 1 (
    echo    מתקין yt-dlp...
    pip install yt-dlp >nul 2>&1
)

echo ✓ תלויות מותקנות

REM Create shortcut on Desktop
echo [3/4] יצירת קצר דרך בשולחן העבודה...

set DESKTOP=%USERPROFILE%\Desktop

REM Create VBS script to make shortcut
(
    echo Set oWS = WScript.CreateObject("WScript.Shell"^)
    echo sLinkFile = "%DESKTOP%\YouSee.lnk"
    echo Set oLink = oWS.CreateLink(sLinkFile^)
    echo oLink.TargetPath = "%INSTALL_DIR%\YouSee.py"
    echo oLink.Arguments = ""
    echo oLink.WorkingDirectory = "%INSTALL_DIR%"
    echo oLink.IconLocation = "%INSTALL_DIR%\icon.ico"
    echo oLink.Description = "YouSee - YouTube Downloader"
    echo oLink.Save
) > create_shortcut.vbs

cscript.exe create_shortcut.vbs >nul 2>&1
del create_shortcut.vbs >nul 2>&1

echo ✓ קצר דרך נוצר בשולחן העבודה

REM Create Start Menu shortcut
echo [4/4] הוספה לתפריט התחלה...

set START_MENU=%APPDATA%\Microsoft\Windows\Start Menu\Programs
mkdir "%START_MENU%\YouSee" >nul 2>&1

(
    echo Set oWS = WScript.CreateObject("WScript.Shell"^)
    echo sLinkFile = "%START_MENU%\YouSee\YouSee.lnk"
    echo Set oLink = oWS.CreateLink(sLinkFile^)
    echo oLink.TargetPath = "%INSTALL_DIR%\YouSee.pyw"
    echo oLink.Arguments = ""
    echo oLink.WorkingDirectory = "%INSTALL_DIR%"
    echo oLink.IconLocation = "%INSTALL_DIR%\icon.ico"
    echo oLink.Description = "YouSee - YouTube Downloader"
    echo oLink.Save
) > create_shortcut.vbs

cscript.exe create_shortcut.vbs >nul 2>&1
del create_shortcut.vbs >nul 2>&1

echo ✓ הוסף לתפריט התחלה

echo.
echo ========================================
echo    ✓ ההתקנה הושלמה בהצלחה!
echo ========================================
echo.
echo תוכל להפעיל את YouSee ממספר מקומות:
echo   • שולחן העבודה - דאבל קליק על YouSee
echo   • תפריט התחלה - חפש "YouSee"
echo.
echo רצה לפתוח עכשיו? (Y/N)
set /p OPEN=
if /i "!OPEN!"=="Y" (
    python YouSee.pyw
)

echo.
pause
