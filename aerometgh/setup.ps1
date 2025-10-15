# AEROMETgh - Quick Setup Script (Windows PowerShell)
# This script automates the setup process for the application

Write-Host "🚀 AEROMETgh - Quick Setup Script" -ForegroundColor Cyan
Write-Host "==================================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is installed
$dockerInstalled = Get-Command docker -ErrorAction SilentlyContinue
$dockerComposeInstalled = Get-Command docker-compose -ErrorAction SilentlyContinue

if ($dockerInstalled -and $dockerComposeInstalled) {
    Write-Host "✅ Docker and Docker Compose detected" -ForegroundColor Green
    Write-Host ""
    Write-Host "Choose setup method:"
    Write-Host "1) Docker (Recommended - Easy setup)"
    Write-Host "2) Manual (Install dependencies locally)"
    $choice = Read-Host "Enter choice (1 or 2)"
    Write-Host ""
} else {
    Write-Host "⚠️  Docker not detected. Using manual setup." -ForegroundColor Yellow
    $choice = "2"
}

if ($choice -eq "1") {
    Write-Host "🐳 Setting up with Docker..." -ForegroundColor Cyan
    Write-Host ""
    
    # Start Docker Compose
    Write-Host "📦 Starting services..." -ForegroundColor Yellow
    docker-compose up -d
    
    # Wait for services to be ready
    Write-Host "⏳ Waiting for services to start..." -ForegroundColor Yellow
    Start-Sleep -Seconds 10
    
    # Seed database
    Write-Host "🌱 Seeding database..." -ForegroundColor Yellow
    docker-compose exec -T backend python -m app.seed
    
    Write-Host ""
    Write-Host "✅ Setup complete!" -ForegroundColor Green
    Write-Host ""
    Write-Host "🎉 Application is ready!" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Access the application:"
    Write-Host "  Frontend: http://localhost:3000"
    Write-Host "  Backend:  http://localhost:8000"
    Write-Host "  API Docs: http://localhost:8000/docs"
    Write-Host ""
    Write-Host "Default credentials:"
    Write-Host "  Username: admin"
    Write-Host "  Password: admin123"
    Write-Host ""
    Write-Host "⚠️  Remember to change the default password!" -ForegroundColor Yellow
    
} else {
    Write-Host "🔧 Manual setup..." -ForegroundColor Cyan
    Write-Host ""
    
    # Check Python
    $pythonInstalled = Get-Command python -ErrorAction SilentlyContinue
    if ($pythonInstalled) {
        Write-Host "✅ Python detected" -ForegroundColor Green
    } else {
        Write-Host "❌ Python not found. Please install Python 3.11+" -ForegroundColor Red
        exit 1
    }
    
    # Check Node.js
    $nodeInstalled = Get-Command node -ErrorAction SilentlyContinue
    if ($nodeInstalled) {
        Write-Host "✅ Node.js detected" -ForegroundColor Green
    } else {
        Write-Host "❌ Node.js not found. Please install Node.js 18+" -ForegroundColor Red
        exit 1
    }
    
    # Check PostgreSQL
    $psqlInstalled = Get-Command psql -ErrorAction SilentlyContinue
    if ($psqlInstalled) {
        Write-Host "✅ PostgreSQL detected" -ForegroundColor Green
    } else {
        Write-Host "❌ PostgreSQL not found. Please install PostgreSQL 15+" -ForegroundColor Red
        exit 1
    }
    
    Write-Host ""
    
    # Backend setup
    Write-Host "📦 Setting up backend..." -ForegroundColor Cyan
    Set-Location backend
    
    # Create virtual environment
    if (-not (Test-Path "venv")) {
        Write-Host "Creating virtual environment..." -ForegroundColor Yellow
        python -m venv venv
    }
    
    # Activate virtual environment
    .\venv\Scripts\Activate.ps1
    
    # Install dependencies
    Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    
    # Copy environment file
    if (-not (Test-Path ".env")) {
        Copy-Item .env.example .env
        Write-Host "⚠️  Please edit backend\.env with your database credentials" -ForegroundColor Yellow
    }
    
    # Create database
    Write-Host ""
    $createDb = Read-Host "Create database 'aerometgh'? (y/n)"
    if ($createDb -eq "y") {
        createdb aerometgh
    }
    
    # Seed database
    $seedDb = Read-Host "Seed database with initial data? (y/n)"
    if ($seedDb -eq "y") {
        python -m app.seed
    }
    
    Set-Location ..
    
    # Frontend setup
    Write-Host ""
    Write-Host "📦 Setting up frontend..." -ForegroundColor Cyan
    Set-Location frontend
    
    # Install dependencies
    Write-Host "Installing Node.js dependencies..." -ForegroundColor Yellow
    npm install
    
    # Copy environment file
    if (-not (Test-Path ".env.local")) {
        Copy-Item .env.local.example .env.local
    }
    
    Set-Location ..
    
    Write-Host ""
    Write-Host "✅ Setup complete!" -ForegroundColor Green
    Write-Host ""
    Write-Host "To start the application:"
    Write-Host ""
    Write-Host "Terminal 1 (Backend):"
    Write-Host "  cd backend"
    Write-Host "  .\venv\Scripts\Activate.ps1"
    Write-Host "  uvicorn app.main:app --reload"
    Write-Host ""
    Write-Host "Terminal 2 (Frontend):"
    Write-Host "  cd frontend"
    Write-Host "  npm run dev"
    Write-Host ""
    Write-Host "Then access:"
    Write-Host "  Frontend: http://localhost:3000"
    Write-Host "  Backend:  http://localhost:8000"
    Write-Host ""
}

Write-Host "📚 For more information, see:"
Write-Host "  - README.md for general documentation"
Write-Host "  - SETUP.md for detailed setup guide"
Write-Host "  - FEATURES.md for feature checklist"
Write-Host ""
Write-Host "Happy coding! 🎉" -ForegroundColor Cyan
