# 🎯 CONTRIBUTING GUIDE - אם תרצה לשנות/להרחיב

## 🤝 Contributing to YouSee

תודה שיש לך עניין לתרום לפרויקט!

---

## 📋 Types of Contributions

### 1. 🐛 Bug Reports
אם מצאת באג:
- ציין בדיוק מה הבעיה
- צעדים להעתקת הבעיה
- מה קורה (לא בסדר)
- מה צריך להיות (בסדר)

### 2. 💡 Feature Requests
רעיון לתכונה חדשה?
- תאר את הרעיון בבירור
- סביבת השימוש
- איך זה יכול להשתפר

### 3. 🔧 Code Improvements
רוצה לתקן קוד?
- Fork הפרויקט
- צור branch חדש
- עשה שינויים
- Pull Request עם תיאור

### 4. 📚 Documentation
שיפורים בתיעוד?
- דקדוק טיפוגרפיה
- הבהרות בהוראות
- דוגמאות חדשות
- תרגום

---

## 🔀 Git Workflow

### Setup
```powershell
# 1. Fork בגיטהאב
# 2. Clone לעצמך
git clone https://github.com/YOUR_USERNAME/YouSee.git
cd YouSee

# 3. Add upstream
git remote add upstream https://github.com/ORIGINAL_OWNER/YouSee.git
```

### Development
```powershell
# 1. צור branch
git checkout -b feature/your-feature-name

# 2. עשה שינויים
# ... edit files ...

# 3. Test
python YouSee.py

# 4. Commit
git add .
git commit -m "feat: Add your feature description"

# 5. Push
git push origin feature/your-feature-name
```

### Pull Request
1. עבור לגיטהאב
2. סוג "New Pull Request"
3. בחר branch שלך
4. תיאור שינויים
5. Submit

---

## 📝 Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (no logic change)
- `refactor`: Code restructuring
- `perf`: Performance improvements
- `test`: Tests
- `chore`: Maintenance

### Examples
```
feat(ui): Add Hebrew language support
fix(download): Fix playlist download error
docs(readme): Add installation guide
refactor(core): Simplify download logic
```

---

## 💻 Development Setup

### Requirements
- Python 3.7+
- Git
- Text editor (VS Code recommended)

### Steps
```powershell
# 1. Clone
git clone https://github.com/YOUR_USERNAME/YouSee.git

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run with debugging
python YouSee.py

# 4. Make changes
# Edit files as needed

# 5. Test changes
python YouSee.py
```

---

## 🧪 Testing

Before submitting:

### Manual Testing
- [ ] Test with single video
- [ ] Test with playlist
- [ ] Test MP4 download
- [ ] Test MP3 download
- [ ] Test subtitle download
- [ ] Test error handling
- [ ] Test on different URLs

### Code Quality
```powershell
# Check for syntax errors
python -m py_compile YouSee.py

# Check for style issues
pip install pylint
pylint YouSee.py
```

---

## 📖 Code Style Guide

### Python Style
- Follow PEP 8
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic
- Max line length: 100 characters

### Example
```python
def download_video(self, url: str) -> bool:
    """
    Download a video from YouTube
    
    Args:
        url: YouTube video URL
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Download logic here
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
```

---

## 🧩 Adding Features

### Steps
1. **Plan**: Open Issue first
2. **Discuss**: Get feedback
3. **Implement**: Create branch and code
4. **Test**: Verify thoroughly
5. **Document**: Update README/CHANGELOG
6. **Submit**: Pull Request

### Example: Adding New Format

```python
# In YouSee.py, in the format_type handling:

elif format_choice == 'webm':  # New format
    ydl_opts['format'] = 'best[ext=webm]/best'
    self.add_log("פורמט: WebM")
```

Then update:
- README.md (add WebM to formats list)
- CHANGELOG.md (new version entry)
- UI (add WebM radio button)

---

## 🆘 Help & Questions

### Resources
- 📖 README.md - Main documentation
- 💬 GitHub Issues - Questions/discussions
- 🔗 GitHub Discussions - General chat

### Getting Help
1. Check existing Issues/PRs
2. Read GITHUB_GUIDE.md
3. Ask in Discussions
4. Open an Issue

---

## 📋 Checklist Before PR

- [ ] Code works locally
- [ ] No Python errors
- [ ] Follows style guide
- [ ] Commit messages are clear
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] No unrelated changes
- [ ] Branch is up-to-date with main

---

## 🎉 Recognition

Contributors will be recognized in:
- README.md Contributors section
- GitHub Contributors page
- CHANGELOG.md

---

## ⚖️ License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## Questions?

Open an Issue or Discussion on GitHub!

**Thank you for contributing!** 🙏

---

Made with ❤️ by the YouSee community
