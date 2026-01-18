# 📚 גיטהאב - מדריך הגרסאות עבור YouSee

## שלב 1️⃣ - הכנה ראשונית

### יצירת ריפוזיטורי בגיטהאב

1. **הכנס לגיטהאב**: https://github.com/new
2. **השם**: `YouSee` (או כל שם שתרצה)
3. **תיאור**: YouTube Downloader App
4. **Public** (כדי שאחרים יוכלו לראות)
5. **הוסף README.md** ✓
6. **בחר Python .gitignore** ✓
7. **Click "Create repository"**

---

## שלב 2️⃣ - הגדרת Git מקומי

### פתח Powershell בתיקיית הפרויקט:

```powershell
cd c:\Users\Binyamin\you
```

### אתחל Git:

```powershell
git init
git config user.name "שמך פה"
git config user.email "your.email@example.com"
```

### הוסף את כל הקבצים:

```powershell
git add .
```

### יצור commit ראשוני:

```powershell
git commit -m "Initial commit: YouSee YouTube Downloader v1.0"
```

### חבר לריפוזיטורי בגיטהאב:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/YouSee.git
git branch -M main
git push -u origin main
```

**הערה**: החלף `YOUR_USERNAME` בשם המשתמש שלך בגיטהאב

---

## שלב 3️⃣ - שמירת גרסאות (Versioning)

### כל פעם שאתה מעדכן את הקוד:

#### 1. בדוק מה השתנה:
```powershell
git status
```

#### 2. הוסף את השינויים:
```powershell
git add .
```

#### 3. צור commit עם הערה:
```powershell
git commit -m "תיאור קצר של השינוי"
```

דוגמאות:
```powershell
git commit -m "Add Hebrew support to UI"
git commit -m "Fix download progress bar"
git commit -m "Add video quality selection feature"
```

#### 4. העלה לגיטהאב:
```powershell
git push
```

---

## שלב 4️⃣ - יצירת גרסאות (Releases)

### סימון גרסה חדשה:

```powershell
# תגית את הגרסה הנוכחית
git tag -a v1.0.1 -m "Fixed subtitle download"

# העלה את התגית לגיטהאב
git push origin v1.0.1
```

### או יצור Release בגיטהאב UI:

1. עבור ל **Releases** בגיטהאב
2. **Create a new release**
3. בחר tag או צור חדש
4. הוסף תיאור
5. **Publish release**

---

## 📝 מדריך Commit Messages טובים

דוגמאות בעברית:

```
✨ Feature: הוסף הורדת כתוביות
🐛 Fix: תיקון בעיה בהורדה של פלייליסט
📚 Docs: עדכון README.md
🎨 Style: שיפור ממשק המשתמש
⚡ Performance: הגבר מהירות הורדה
🔧 Config: עדכון requirements.txt
```

---

## 📊 בדיקת היסטוריה

### ראה את כל ה-commits:
```powershell
git log --oneline
```

### ראה את השינויים בקובץ מסוים:
```powershell
git log -p YouSee.py
```

### ראה הבדלים לא שמורים:
```powershell
git diff
```

---

## ⚠️ דברים חשובים

✅ **כל פעם לפני לחיצת push:**
- ודא שהקוד עובד
- עדכן את `requirements.txt`
- תעדכן את `README.md` אם יש שינויים חשובים

❌ **אל תעלה:**
- קבצי הורדה (`Downloads/` - כבר ב-.gitignore)
- קבצי settings (`yousee_settings.json` - כבר ב-.gitignore)
- סיסמאות או מידע רגיש

---

## 🔄 עדכון מהריפוזיטורי

אם עבדת במחשב אחר:

```powershell
git pull
```

---

## עזרה נוסף?

```powershell
# עזרה כללית לגיט
git --help

# עזרה לפקודה מסוימת
git commit --help
```

**בהצלחה!** 🎬✨
