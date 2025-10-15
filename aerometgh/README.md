# AEROMETgh - Aviation Weather Report Management System

A comprehensive web application for Ghana's airport meteorological stations to digitally enter and manage METAR, TAF, and SYNOP reports.

## 🚀 Features

### Authentication & User Management
- Login with Station ICAO Code + User Credentials
- Role-based access control (Observer & Admin)
- JWT-based authentication and session management
- Station selection during signup

### Dashboard
- Station name and current month display
- Weekly tabs (Week 1-4) for organized viewing
- Report status cards:
  - Submitted reports
  - Pending reports
  - Missed reports
  - Completion progress bar

### METAR Input Form
- Comprehensive form fields following WMO standards:
  - Date and Time (UTC)
  - Wind (e.g., 22010KT)
  - Visibility (e.g., 8000, CAVOK)
  - Weather phenomena (e.g., -RA)
  - Cloud layers (up to 3)
  - Temperature/Dewpoint
  - QNH pressure
  - Remarks
- Real-time validation with error highlighting
- Copy last entry feature
- Auto-filled observer information

### Report Management
- Comprehensive table view with sorting and filtering
- Filter by week, month, and year
- Status tracking (Submitted, Pending, Missed)
- Audit trail for all edits
- Admin comment/edit capabilities

### Notifications
- Admin broadcast messages to all stations
- Station-specific alerts
- Notification bar on dashboard
- Expiration date support

### Data Export
- Export monthly reports to Excel
- Separate sheets for each week
- Filename pattern: `{ICAO}_METAR_{Month}_{Year}.xlsx`
- Admin-only feature

### Progressive Web App (PWA)
- Offline mode support
- Cache recent data
- Background sync when online
- Mobile-responsive design

### Additional Features
- Dark/Light mode toggle
- Fully responsive (desktop, tablet, mobile)
- Real-time validation
- Completeness tracking
- Future: Visual analytics with charts

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Next.js 14, React, TypeScript, TailwindCSS |
| **Backend** | FastAPI (Python 3.11) |
| **Database** | PostgreSQL |
| **Authentication** | JWT |
| **State Management** | Zustand |
| **Data Export** | openpyxl |
| **Charts** | Recharts (Phase 2) |
| **Containerization** | Docker & Docker Compose |

## 📋 Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (optional)

## 🚀 Quick Start

### Option 1: Using Docker (Recommended)

1. **Clone the repository**
```bash
cd aerometgh
```

2. **Start all services**
```bash
docker-compose up -d
```

3. **Seed the database** (in a new terminal)
```bash
docker-compose exec backend python -m app.seed
```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Create PostgreSQL database**
```bash
createdb aerometgh
```

6. **Seed the database**
```bash
python -m app.seed
```

7. **Run the backend**
```bash
uvicorn app.main:app --reload
```

Backend will be available at http://localhost:8000

#### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Set up environment variables**
```bash
cp .env.local.example .env.local
# Edit .env.local if needed
```

4. **Run the frontend**
```bash
npm run dev
```

Frontend will be available at http://localhost:3000

## 👤 Default Credentials

After seeding the database, use these credentials:

**Admin Account:**
- Email: admin@aerometgh.com
- Username: admin
- Password: admin123

**⚠️ Important:** Change the default password immediately in production!

## 🏢 Pre-configured Stations

The system comes pre-configured with Ghana's major airports:

| ICAO | Airport | Location |
|------|---------|----------|
| DGAA | Kotoka International Airport | Accra |
| DGSI | Kumasi Airport | Kumasi |
| DGLE | Tamale Airport | Tamale |
| DGTK | Sunyani Airport | Sunyani |
| DGLW | Wa Airport | Wa |

## 📱 Using the Application

### For Observers

1. **Sign Up**
   - Visit `/signup`
   - Fill in your details
   - Select your station from the popup
   - Create account

2. **Submit Reports**
   - Navigate to Dashboard
   - Click "New METAR Report"
   - Fill in observation data
   - Use "Copy Last Entry" for similar conditions
   - Submit report

3. **View Reports**
   - Click "View All Reports"
   - Filter by week, month, or year
   - Sort by date or time

### For Admins

1. **Manage Users**
   - Access admin panel
   - Create/edit user accounts
   - Assign stations to observers

2. **Create Alerts**
   - Navigate to Notifications
   - Click "New Alert"
   - Select target station or broadcast to all
   - Set expiration date (optional)

3. **Export Data**
   - Go to Reports page
   - Select month and year
   - Click "Export" button
   - Download Excel file with weekly sheets

## 🔒 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- Role-based access control
- CORS protection
- SQL injection prevention via SQLAlchemy ORM
- Input validation and sanitization

## 📊 Database Schema

Key models:
- **Users**: Authentication and role management
- **Stations**: Airport metadata
- **Reports**: METAR/TAF/SYNOP observations
- **Notifications**: Admin alerts and messages
- **AuditLog**: Track all changes

## 🎨 UI Features

- Modern, clean interface
- Dark/Light mode support
- Responsive design (mobile, tablet, desktop)
- Loading states and error handling
- Toast notifications
- Accessible (WCAG compliant)

## 🌐 API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📦 Project Structure

```
aerometgh/
├── backend/
│   ├── app/
│   │   ├── routers/      # API endpoints
│   │   ├── models.py     # Database models
│   │   ├── schemas.py    # Pydantic schemas
│   │   ├── auth.py       # Authentication logic
│   │   ├── config.py     # Configuration
│   │   ├── database.py   # Database connection
│   │   ├── main.py       # FastAPI app
│   │   └── seed.py       # Database seeding
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/          # Next.js pages
│   │   ├── components/   # React components
│   │   └── lib/          # Utilities and API
│   ├── public/           # Static files & PWA
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚢 Deployment

### Using Docker Compose (Production)

1. **Update environment variables**
   - Set strong SECRET_KEY
   - Configure production database
   - Set ALLOWED_ORIGINS

2. **Deploy**
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Manual Deployment

Recommended platforms:
- **Backend**: Render, Railway, AWS EC2
- **Frontend**: Vercel, Netlify
- **Database**: AWS RDS, Railway PostgreSQL

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📞 Support

For support or questions, please contact the development team.

## 🙏 Acknowledgments

- Ghana Meteorological Agency
- World Meteorological Organization (WMO)
- International Civil Aviation Organization (ICAO)

---

**Built with ❤️ for Ghana's Aviation Weather Services**
