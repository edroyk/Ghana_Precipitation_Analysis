# AEROMETgh - Setup Guide

This guide will help you set up the AEROMETgh application in VSCode.

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

### Required Software
- **Node.js** (v18 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.11 or higher) - [Download](https://www.python.org/)
- **PostgreSQL** (v15 or higher) - [Download](https://www.postgresql.org/)
- **Git** - [Download](https://git-scm.com/)
- **VSCode** - [Download](https://code.visualstudio.com/)

### Optional (for Docker setup)
- **Docker Desktop** - [Download](https://www.docker.com/products/docker-desktop/)

## 🚀 Getting Started in VSCode

### Step 1: Open the Project

1. Open VSCode
2. Click `File` → `Open Folder` (or `Open Workspace from File`)
3. Navigate to the `aerometgh` directory
4. Select `aerometgh.code-workspace` to open the multi-root workspace

### Step 2: Install Recommended Extensions

When you open the workspace, VSCode will prompt you to install recommended extensions. Click "Install All" to install:
- Python
- Prettier
- ESLint
- Tailwind CSS IntelliSense
- Docker
- Thunder Client (API testing)
- Error Lens

Or manually install them from the Extensions panel (Ctrl+Shift+X).

## 🐳 Quick Setup with Docker (Easiest)

### 1. Start All Services

Open a terminal in VSCode (Ctrl+`) and run:

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database (port 5432)
- Backend API (port 8000)
- Frontend app (port 3000)

### 2. Seed the Database

```bash
docker-compose exec backend python -m app.seed
```

### 3. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### 4. Login

Use these default credentials:
- **Username**: admin
- **Password**: admin123

**⚠️ Change the password after first login!**

## 🔧 Manual Setup (Without Docker)

### Backend Setup

1. **Open terminal in Backend folder**
   - In VSCode, right-click on "Backend" folder
   - Select "Open in Integrated Terminal"

2. **Create virtual environment**
```bash
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
# Copy the example file
cp .env.example .env

# Edit .env and update:
# - DATABASE_URL (your PostgreSQL connection string)
# - SECRET_KEY (generate a secure random key)
```

5. **Create PostgreSQL database**
```bash
# Using psql:
createdb aerometgh

# Or using PostgreSQL GUI (pgAdmin, DBeaver, etc.)
```

6. **Seed the database**
```bash
python -m app.seed
```

7. **Run the backend**
```bash
uvicorn app.main:app --reload
```

Backend should now be running at http://localhost:8000

### Frontend Setup

1. **Open terminal in Frontend folder**
   - Right-click on "Frontend" folder
   - Select "Open in Integrated Terminal"

2. **Install dependencies**
```bash
npm install
```

3. **Set up environment variables**
```bash
# Copy the example file
cp .env.local.example .env.local

# Edit if needed (default should work):
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. **Run the frontend**
```bash
npm run dev
```

Frontend should now be running at http://localhost:3000

## 🐛 Debugging in VSCode

### Debug Backend (FastAPI)

1. Go to Run and Debug (Ctrl+Shift+D)
2. Select "Python: FastAPI" from dropdown
3. Press F5 to start debugging
4. Set breakpoints by clicking left of line numbers

### Debug Frontend (Next.js)

1. Go to Run and Debug
2. Select "Next.js: debug server-side"
3. Press F5
4. Debug both server and client code

### Debug Full Stack

1. Select "Full Stack" from dropdown
2. Press F5 to debug both backend and frontend simultaneously

## 🧪 Testing the Setup

### 1. Test Backend

Open http://localhost:8000/docs in your browser. You should see:
- Swagger UI with all API endpoints
- Try the `/health` endpoint - should return `{"status": "healthy"}`

### 2. Test Frontend

Open http://localhost:3000:
- You should see the login page
- Try logging in with admin credentials
- You should reach the dashboard

### 3. Test API from VSCode

1. Install Thunder Client extension
2. Import the API collection (if provided)
3. Test endpoints directly from VSCode

## 📁 Project Structure

```
aerometgh/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── routers/        # API endpoints
│   │   ├── models.py       # Database models
│   │   ├── schemas.py      # Pydantic validation
│   │   ├── auth.py         # Authentication
│   │   └── main.py         # FastAPI app
│   ├── requirements.txt
│   └── .env               # Environment variables
│
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── app/           # Pages (Next.js App Router)
│   │   ├── components/    # React components
│   │   └── lib/           # API client, utilities
│   ├── public/            # Static files, PWA manifest
│   ├── package.json
│   └── .env.local         # Environment variables
│
├── .vscode/               # VSCode configuration
├── docker-compose.yml     # Docker setup
└── README.md             # Main documentation
```

## 🔑 Environment Variables

### Backend (.env)

```env
DATABASE_URL=postgresql://user:pass@localhost:5432/aerometgh
SECRET_KEY=your-super-secret-key-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🎯 Common Tasks

### Create a new user

```bash
# In backend terminal:
python -c "from app.seed import seed_admin_user; seed_admin_user()"
```

### Reset database

```bash
# Stop backend
# Drop and recreate database
dropdb aerometgh
createdb aerometgh

# Run seed again
python -m app.seed
```

### Install new Python package

```bash
# In backend terminal with venv activated:
pip install package-name
pip freeze > requirements.txt
```

### Install new npm package

```bash
# In frontend terminal:
npm install package-name
```

## 🚨 Troubleshooting

### Backend won't start

1. Check PostgreSQL is running:
   ```bash
   # Mac/Linux:
   pg_isready
   
   # Windows:
   pg_ctl status
   ```

2. Verify DATABASE_URL in `.env`

3. Check Python version:
   ```bash
   python --version  # Should be 3.11+
   ```

### Frontend won't start

1. Clear Next.js cache:
   ```bash
   rm -rf .next
   npm run dev
   ```

2. Reinstall dependencies:
   ```bash
   rm -rf node_modules
   npm install
   ```

### Database connection errors

1. Check PostgreSQL is running on port 5432
2. Verify credentials in DATABASE_URL
3. Ensure database `aerometgh` exists

### CORS errors

1. Check ALLOWED_ORIGINS in backend `.env`
2. Should include: `http://localhost:3000`

### Port already in use

```bash
# Kill process on port 8000 (backend)
# Mac/Linux:
lsof -ti:8000 | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000 (frontend)
# Similar commands with port 3000
```

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Docker Documentation](https://docs.docker.com/)

## 🆘 Getting Help

If you encounter issues:

1. Check the error message carefully
2. Review this setup guide
3. Check the main README.md
4. Search existing GitHub issues
5. Create a new issue with:
   - Error message
   - Steps to reproduce
   - Your environment (OS, versions)

## ✅ Verify Installation

Run these commands to verify everything is set up:

```bash
# Check Python version
python --version

# Check Node version
node --version

# Check PostgreSQL
psql --version

# Check Docker (if using)
docker --version
docker-compose --version
```

All versions should meet the prerequisites listed at the top of this guide.

---

**You're all set! 🎉**

Visit http://localhost:3000 and start using AEROMETgh!
