#!/bin/bash
# YouSee Update Script
# סקריפט עדכון YouSee

echo "🔄 YouSee - Update Script"
echo "=========================="
echo ""

# Check for updates
echo "📡 בדיקת עדכונים..."
git fetch origin

# Check if there are updates
if [ $(git rev-parse HEAD) != $(git rev-parse origin/main) ]; then
    echo "✓ עדכונים זמינים!"
    echo ""
    read -p "האם להוריד את העדכונים? (Y/N): " choice
    
    if [ "$choice" = "Y" ] || [ "$choice" = "y" ]; then
        git pull origin main
        echo "✓ עדכון הושלם!"
        
        # Reinstall dependencies
        echo ""
        echo "⚙️  עדכון תלויות..."
        pip install -r requirements.txt --upgrade
        echo "✓ תלויות עודכנו!"
        
        echo ""
        echo "✅ היישום עודכן בהצלחה!"
    fi
else
    echo "✓ כבר בגרסה העדכנית!"
fi

echo ""
pause
