"""
יוצר אייקון לתוכנת YouSee
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    """יצירת אייקון ICO לאפליקציה"""
    
    # יצירת תמונה עם רקע אדום (YouTube Red)
    size = 256
    img = Image.new('RGB', (size, size), color='#FF0000')
    draw = ImageDraw.Draw(img)
    
    # ציור משולש play לבן
    triangle_margin = 60
    points = [
        (triangle_margin, triangle_margin),  # חלק עליון שמאל
        (triangle_margin, size - triangle_margin),  # חלק תחתון שמאל
        (size - triangle_margin, size // 2),  # חלק ימין (נקודה)
    ]
    
    draw.polygon(points, fill='white')
    
    # שמירה כ-ICO
    # Python PIL לא תומך ישירות ב-ICO, אז נשמור כ-PNG ונוריד כלי המרה
    try:
        img.save('icon.png')
        print("✓ icon.png נוצר בהצלחה")
        
        # נסיון שימוש בـ PIL לשמירה כ-ICO
        icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
        icons = [img.resize(size, Image.Resampling.LANCZOS) for size in icon_sizes]
        icons[0].save('icon.ico', sizes=icon_sizes)
        print("✓ icon.ico נוצר בהצלחה")
        
    except Exception as e:
        print(f"הערה: {e}")
        print("יוצרים icon בעזרת Python PIL")
        # Save as PNG at least
        img.save('icon.png')
        print("✓ icon.png נוצר בהצלחה (יוסקו icon.ico)")

if __name__ == "__main__":
    try:
        from PIL import Image, ImageDraw
        create_icon()
    except ImportError:
        print("התקנת PIL...")
        os.system("pip install Pillow")
        create_icon()
