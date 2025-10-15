#!/bin/bash

# AEROMETgh - Quick Setup Script
# This script automates the setup process for the application

set -e

echo "🚀 AEROMETgh - Quick Setup Script"
echo "=================================="
echo ""

# Check if Docker is installed
if command -v docker &> /dev/null && command -v docker-compose &> /dev/null; then
    echo "✅ Docker and Docker Compose detected"
    echo ""
    echo "Choose setup method:"
    echo "1) Docker (Recommended - Easy setup)"
    echo "2) Manual (Install dependencies locally)"
    read -p "Enter choice (1 or 2): " choice
    echo ""
else
    echo "⚠️  Docker not detected. Using manual setup."
    choice=2
fi

if [ "$choice" = "1" ]; then
    echo "🐳 Setting up with Docker..."
    echo ""
    
    # Start Docker Compose
    echo "📦 Starting services..."
    docker-compose up -d
    
    # Wait for services to be ready
    echo "⏳ Waiting for services to start..."
    sleep 10
    
    # Seed database
    echo "🌱 Seeding database..."
    docker-compose exec -T backend python -m app.seed
    
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "🎉 Application is ready!"
    echo ""
    echo "Access the application:"
    echo "  Frontend: http://localhost:3000"
    echo "  Backend:  http://localhost:8000"
    echo "  API Docs: http://localhost:8000/docs"
    echo ""
    echo "Default credentials:"
    echo "  Username: admin"
    echo "  Password: admin123"
    echo ""
    echo "⚠️  Remember to change the default password!"
    
else
    echo "🔧 Manual setup..."
    echo ""
    
    # Check Python
    if command -v python3 &> /dev/null; then
        echo "✅ Python detected"
        PYTHON_CMD=python3
    elif command -v python &> /dev/null; then
        echo "✅ Python detected"
        PYTHON_CMD=python
    else
        echo "❌ Python not found. Please install Python 3.11+"
        exit 1
    fi
    
    # Check Node.js
    if command -v node &> /dev/null; then
        echo "✅ Node.js detected"
    else
        echo "❌ Node.js not found. Please install Node.js 18+"
        exit 1
    fi
    
    # Check PostgreSQL
    if command -v psql &> /dev/null; then
        echo "✅ PostgreSQL detected"
    else
        echo "❌ PostgreSQL not found. Please install PostgreSQL 15+"
        exit 1
    fi
    
    echo ""
    
    # Backend setup
    echo "📦 Setting up backend..."
    cd backend
    
    # Create virtual environment
    if [ ! -d "venv" ]; then
        echo "Creating virtual environment..."
        $PYTHON_CMD -m venv venv
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    echo "Installing Python dependencies..."
    pip install -r requirements.txt
    
    # Copy environment file
    if [ ! -f ".env" ]; then
        cp .env.example .env
        echo "⚠️  Please edit backend/.env with your database credentials"
    fi
    
    # Create database
    echo ""
    read -p "Create database 'aerometgh'? (y/n): " create_db
    if [ "$create_db" = "y" ]; then
        createdb aerometgh || echo "Database might already exist"
    fi
    
    # Seed database
    read -p "Seed database with initial data? (y/n): " seed_db
    if [ "$seed_db" = "y" ]; then
        $PYTHON_CMD -m app.seed
    fi
    
    cd ..
    
    # Frontend setup
    echo ""
    echo "📦 Setting up frontend..."
    cd frontend
    
    # Install dependencies
    echo "Installing Node.js dependencies..."
    npm install
    
    # Copy environment file
    if [ ! -f ".env.local" ]; then
        cp .env.local.example .env.local
    fi
    
    cd ..
    
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "To start the application:"
    echo ""
    echo "Terminal 1 (Backend):"
    echo "  cd backend"
    echo "  source venv/bin/activate"
    echo "  uvicorn app.main:app --reload"
    echo ""
    echo "Terminal 2 (Frontend):"
    echo "  cd frontend"
    echo "  npm run dev"
    echo ""
    echo "Then access:"
    echo "  Frontend: http://localhost:3000"
    echo "  Backend:  http://localhost:8000"
    echo ""
fi

echo "📚 For more information, see:"
echo "  - README.md for general documentation"
echo "  - SETUP.md for detailed setup guide"
echo "  - FEATURES.md for feature checklist"
echo ""
echo "Happy coding! 🎉"
