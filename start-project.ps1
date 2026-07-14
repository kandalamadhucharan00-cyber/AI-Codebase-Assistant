# AI Codebase Assistant - Startup Script

Write-Host "🚀 Starting AI Codebase Assistant..." -ForegroundColor Cyan
Write-Host ""

# Start Backend
Write-Host "📦 Starting Backend (FastAPI)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; .\venv\Scripts\Activate.ps1; python -m uvicorn app.main:app --reload"

Start-Sleep -Seconds 2

# Start Frontend
Write-Host "🎨 Starting Frontend (React + Vite)..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm run dev"

Start-Sleep -Seconds 3

Write-Host ""
Write-Host "✅ Services are starting..." -ForegroundColor Green
Write-Host ""
Write-Host "📍 Backend: http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "📍 API Docs: http://127.0.0.1:8000/docs" -ForegroundColor Cyan
Write-Host "📍 Frontend: http://127.0.0.1:5173" -ForegroundColor Cyan
Write-Host ""
Write-Host "⏳ Wait a few seconds for services to initialize..." -ForegroundColor Yellow
Write-Host ""

Start-Sleep -Seconds 5

# Open browser
Write-Host "🌐 Opening browser..." -ForegroundColor Magenta
Start-Process "http://127.0.0.1:5173"

Write-Host ""
Write-Host "🎉 AI Codebase Assistant is ready!" -ForegroundColor Green
Write-Host "Press any key to exit this window (services will keep running)..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
