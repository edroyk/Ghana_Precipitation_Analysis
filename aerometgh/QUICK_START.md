# ⚡ AEROMETgh - Quick Start Guide

> **Get up and running in 5 minutes!**

## 🚀 Fastest Way to Start

### Prerequisites
- Docker Desktop installed ([Download](https://www.docker.com/products/docker-desktop/))

### Steps

1. **Open terminal in the `aerometgh` folder**

2. **Start everything with one command:**
   ```bash
   docker-compose up -d
   ```

3. **Seed the database:**
   ```bash
   docker-compose exec backend python -m app.seed
   ```

4. **Open your browser:**
   - Go to http://localhost:3000

5. **Login:**
   - Username: `admin`
   - Password: `admin123`

**That's it! You're ready to use AEROMETgh! 🎉**

---

## 🖥️ For VSCode Users

### Opening in VSCode

1. Open VSCode
2. `File` → `Open Workspace from File`
3. Select `aerometgh.code-workspace`
4. Install recommended extensions when prompted

### Running from VSCode

**Quick Method:**
- Press `Ctrl+Shift+D` (Run and Debug)
- Select "Full Stack" from dropdown
- Press `F5`

**Manual Method:**
- Open two terminals in VSCode
- Terminal 1 (Backend):
  ```bash
  cd backend
  source venv/bin/activate  # Windows: venv\Scripts\activate
  uvicorn app.main:app --reload
  ```
- Terminal 2 (Frontend):
  ```bash
  cd frontend
  npm run dev
  ```

---

## 📚 Key URLs

| Service | URL |
|---------|-----|
| **Main App** | http://localhost:3000 |
| **API** | http://localhost:8000 |
| **API Docs** | http://localhost:8000/docs |
| **Database** | localhost:5432 |

---

## 🎯 First Steps After Login

1. **Change Admin Password**
   - Important for security!

2. **Create Observer Account**
   - Go to Signup page
   - Select a station
   - Create account

3. **Submit First Report**
   - Login as observer
   - Click "New METAR Report"
   - Fill in weather data
   - Submit

4. **View Reports**
   - Dashboard shows weekly stats
   - "View All Reports" shows table
   - Filter by week/month/year

5. **Create Alert (Admin)**
   - Go to Notifications
   - Click "New Alert"
   - Select station or broadcast to all
   - Send message

---

## 🔧 Common Commands

### Docker Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Restart services
docker-compose restart

# Rebuild images
docker-compose up -d --build
```

### Manual Setup (Without Docker)

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.seed
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

---

## 🧪 Test the Setup

### 1. Health Check
Open http://localhost:8000/health
- Should return: `{"status": "healthy"}`

### 2. API Docs
Open http://localhost:8000/docs
- Should see Swagger UI with all endpoints

### 3. Frontend
Open http://localhost:3000
- Should see login page
- Try logging in with admin credentials

### 4. Database
```bash
# Connect to database
docker-compose exec postgres psql -U aerometgh_user -d aerometgh

# List tables
\dt

# Exit
\q
```

---

## 🐛 Troubleshooting

### Port Already in Use?

```bash
# Kill process on port 3000 (frontend)
# Mac/Linux:
lsof -ti:3000 | xargs kill -9

# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

### Can't Connect to Database?

```bash
# Check if PostgreSQL is running
docker-compose ps

# Restart database
docker-compose restart postgres
```

### Frontend Won't Start?

```bash
# Clear cache and reinstall
cd frontend
rm -rf .next node_modules
npm install
npm run dev
```

### Backend Errors?

```bash
# Check logs
docker-compose logs backend

# Restart backend
docker-compose restart backend
```

---

## 📖 More Help

| Document | Purpose |
|----------|---------|
| **README.md** | Full documentation |
| **SETUP.md** | Detailed setup guide |
| **FEATURES.md** | Complete feature list |
| **IMPORT_TO_VSCODE.md** | VSCode configuration |
| **PROJECT_SUMMARY.md** | Project overview |

---

## 🎓 Learning Path

### Day 1: Get Familiar
- [x] Install and run application
- [x] Login as admin
- [x] Explore dashboard
- [x] Create a test report

### Day 2: Observer Workflow
- [x] Create observer account
- [x] Submit METAR reports
- [x] Use "Copy Last Entry"
- [x] View report history

### Day 3: Admin Features
- [x] Create station alerts
- [x] Export reports to Excel
- [x] Manage users
- [x] Monitor completeness

### Day 4: Advanced
- [x] Dark/Light mode
- [x] Mobile responsiveness
- [x] Offline mode (PWA)
- [x] API exploration

---

## 💡 Pro Tips

1. **Use "Copy Last Entry"** - Saves time when conditions are similar
2. **Weekly tabs** - Organize reports by week for easier tracking
3. **Dark mode** - Toggle for comfortable night shifts
4. **Excel export** - Monthly reports for record keeping
5. **Notifications** - Check dashboard for important alerts
6. **Mobile** - Install as PWA on your phone for portable access

---

## ✅ Checklist for Production

Before deploying to production:

- [ ] Change default admin password
- [ ] Update SECRET_KEY in `.env`
- [ ] Set production DATABASE_URL
- [ ] Configure ALLOWED_ORIGINS
- [ ] Enable HTTPS/SSL
- [ ] Set up database backups
- [ ] Configure monitoring
- [ ] Test all features
- [ ] Train users
- [ ] Prepare support documentation

---

## 🆘 Need Immediate Help?

1. **Check logs**: `docker-compose logs -f`
2. **Restart everything**: `docker-compose restart`
3. **Review docs**: Open `README.md`
4. **Test connection**: Visit http://localhost:8000/health

---

## 🎉 Success!

If you can:
- ✅ Login at http://localhost:3000
- ✅ See the dashboard
- ✅ Create a new report
- ✅ View reports table

**You're all set! Happy reporting! 🌤️**

---

*For detailed information, see the complete documentation in the project root.*
