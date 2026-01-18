# 🖥️ דרך התקנה מלאה - YouSee

## שלב ראשון: התקנה בסיסית

### 1. בדיקת Python

פתח Powershell (לחץ Windows + R, הקלד `powershell`, Enter)

בדוק שPython מותקן:
```powershell
python --version
```

אם זה לא עובד, הורד Python מ: https://www.python.org

**חשוב!** בזמן ההתקנה, בחר בתיבה: `✓ Add Python to PATH`

---

## שלב שני: התקנת התלויות

בתיקיית הפרויקט, הרץ:

```powershell
pip install yt-dlp
```

אם בא לך גם לטמן אייקון יפה (אופציונלי):
```powershell
pip install Pillow
```

---

## שלב שלישי: יצירת קצר דרך בשולחן העבודה

### דרך 1: שימוש ב-Batch (פשוט ביותר)

פשוט הרץ:
```powershell
.\install.bat
```

זה יעשה הכל בעצמו! ✨

### דרך 2: ידני (אם install.bat לא עובד)

1. כנס ל: `C:\Users\[שמך]\Desktop`
2. לחץ ימין → New → Shortcut
3. בשדה "Location", הכנס:
```
pythonw.exe "C:\Users\Binyamin\you\YouSee.pyw"
```
4. בשדה "Name", כתוב: `YouSee`
5. לחץ Next
6. בחר "Advanced", וודא ש"Run as administrator" לא מסומן
7. לחץ Finish

---

## שלב רביעי: הפעלת האפליקציה

**עכשיו, לחץ דאבל קליק על שולחן העבודה על:**
- `YouSee` (אם התקנת קצר דרך)
- או `YouSee.pyw` (בתיקיית הפרויקט)

האפליקציה אמורה להיפתח תוך שנייה! 🎬

---

## ✅ בדיקה שהכל עובד

### אם האפליקציה לא נפתחת:

1. **פתח Powershell בתיקיית הפרויקט:**
```powershell
cd C:\Users\Binyamin\you
```

2. **הרץ ישירות:**
```powershell
python YouSee.pyw
```

אם זה מעלה שגיאה, שלח אותה לי!

---

## 📥 הורדת FFmpeg (אופציונלי אבל מומלץ)

FFmpeg דרוש להורדה באיכות 1080p ולהמרה ל-MP3.

1. הורד מ: https://www.ffmpeg.org/download.html
2. בחר את הגרסה של Windows
3. חלץ לתיקיה קלה (למשל `C:\ffmpeg`)
4. הוסף ל-PATH:
   - Windows + Pause/Break → Advanced system settings
   - Environment variables
   - בחר `Path` → Edit
   - Add: `C:\ffmpeg\bin`

---

## 🎬 סיכום

✅ Python מותקן
✅ yt-dlp מותקן
✅ קצר דרך בשולחן העבודה
✅ לחץ על YouSee להפעלה!

**עכשיו אתה מוכן להוריד מיוטיוב! 🎉**

---

## 🆘 עזרה מהירה

| בעיה | פתרון |
|------|--------|
| "pythonw not found" | Python לא בPATH, התקן מחדש עם ✓ Add to PATH |
| "yt_dlp not found" | הרץ: `pip install yt-dlp` |
| "Connection error" | בדוק אינטרנט, נסה URL אחר |
| "FFmpeg not found" | הורד FFmpeg (אופציונלי) |

