# Quick Setup Script for VidChat
# Run this after setting up MySQL database

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  VidChat Setup Script" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment is activated
if ($env:VIRTUAL_ENV) {
    Write-Host "[✓] Virtual environment is active" -ForegroundColor Green
} else {
    Write-Host "[!] Activating virtual environment..." -ForegroundColor Yellow
    & .\.venv\Scripts\Activate.ps1
}

Write-Host ""
Write-Host "Step 1: Creating database migrations..." -ForegroundColor Cyan
python manage.py makemigrations

Write-Host ""
Write-Host "Step 2: Applying migrations to database..." -ForegroundColor Cyan
python manage.py migrate

Write-Host ""
Write-Host "Step 3: Creating media directories..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path "media\avatars" | Out-Null
New-Item -ItemType Directory -Force -Path "media\chat_attachments" | Out-Null
Write-Host "[✓] Media directories created" -ForegroundColor Green

Write-Host ""
Write-Host "Step 4: Collecting static files..." -ForegroundColor Cyan
python manage.py collectstatic --noinput

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  Setup Complete!" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Create a superuser: python manage.py createsuperuser"
Write-Host "2. In a separate terminal, run: cd theme\static_src && npm install && npm run dev"
Write-Host "3. Start the server: python manage.py runserver"
Write-Host ""
Write-Host "Then open: http://127.0.0.1:8000/" -ForegroundColor Cyan
Write-Host ""
