import os
from yt_dlp import YoutubeDL

def download_from_youtube():
    # בחירת סוג התוכן והפורמט
    content_type = input("להורדת שיר/סרטון הקש (s), לפלייליסט הקש (p): ").strip().lower()
    format_type = input("בחר פורמט: וידאו (mp4) או אודיו (mp3): ").strip().lower()
    url = input("הכנס את הקישור מיוטיוב: ").strip()

    # יצירת תיקיית הורדות אם לא קיימת
    download_path = 'Downloads'
    if not os.path.exists(download_path):
        os.makedirs(download_path)

    # הגדרות בסיסיות
    ydl_opts = {
        'outtmpl': f'{download_path}/%(title)s.%(ext)s',
        'ignoreerrors': True,
        'nocheckcertificate': True,  # עוקף בעיות SSL
        'restrictfilenames': True,   # מונע תווים בעייתיים בשם הקובץ
    }

    # הגדרות ספציפיות לפורמט
    if format_type == 'mp4':
        ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4'
    elif format_type == 'mp3':
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })

    # הגדרה לפלייליסט או שיר בודד
    if content_type == 's':
        ydl_opts['noplaylist'] = True
    else:
        ydl_opts['yesplaylist'] = True

    try:
        with YoutubeDL(ydl_opts) as ydl:
            print("מתחיל בהורדה, ב"ה זה יקח רגע...")
            ydl.download([url])
        print("ההורדה הסתיימה בהצלחה!")
    except Exception as e:
        print(f"קרתה שגיאה: {e}")

if __name__ == "__main__":
    download_from_youtube()