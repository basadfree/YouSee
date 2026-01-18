#!/usr/bin/env powershell
# YouSee - Setup Git Repository
# סקריפט הגדרת גיטהאב

Write-Host ""
Write-Host "🔐 YouSee - Git Setup Script" -ForegroundColor Cyan
Write-Host "=============================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
Write-Host "📡 בדיקת Git..." -ForegroundColor Yellow
try {
    $gitVersion = git --version
    Write-Host "✓ Git found: $gitVersion" -ForegroundColor Green
}
catch {
    Write-Host "✗ Git is not installed!" -ForegroundColor Red
    Write-Host "Download from: https://git-scm.com" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Get user info
Write-Host "📝 הקלדת פרטים אישיים:" -ForegroundColor Cyan
$name = Read-Host "שם (name)"
$email = Read-Host "אימייל (email)"

# Configure git
Write-Host ""
Write-Host "⚙️  הגדרת Git..." -ForegroundColor Yellow

git config user.name $name
git config user.email $email

Write-Host "✓ Git configured locally" -ForegroundColor Green

# Initialize repo if not exists
if (-not (Test-Path .git)) {
    Write-Host "📦 Initializing repository..." -ForegroundColor Yellow
    git init
    Write-Host "✓ Repository initialized" -ForegroundColor Green
}

# Add and commit
Write-Host ""
Write-Host "💾 יצירת commit ראשוני..." -ForegroundColor Cyan

git add .
git commit -m "Initial commit: YouSee YouTube Downloader v1.0"

Write-Host "✓ Initial commit created" -ForegroundColor Green

# Add remote
Write-Host ""
Write-Host "🔗 הוסף קישור לגיטהאב:" -ForegroundColor Cyan
$repoUrl = Read-Host "GitHub Repository URL (e.g., https://github.com/username/YouSee.git)"

if ($repoUrl) {
    git remote add origin $repoUrl
    git branch -M main
    Write-Host "✓ Remote added" -ForegroundColor Green
    
    Write-Host ""
    Write-Host "🚀 עכשיו אתה יכול להעלות לגיטהאב:" -ForegroundColor Cyan
    Write-Host "  git push -u origin main" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "✅ הגדרת Git הושלמה!" -ForegroundColor Green
Write-Host ""
Write-Host "הוראות נוספות ב: GITHUB_GUIDE.md" -ForegroundColor Cyan
Write-Host ""
