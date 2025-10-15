"""
Seed script to populate database with initial data for Ghana's airports
"""
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import Base, Station, User, UserRole
from .auth import get_password_hash


def seed_stations(db: Session):
    """Seed Ghana airport stations"""
    stations = [
        {
            "icao_code": "DGAA",
            "name": "Kotoka International Airport",
            "location": "Accra",
            "latitude": 5.6052,
            "longitude": -0.1667,
            "elevation": 205
        },
        {
            "icao_code": "DGSI",
            "name": "Kumasi Airport",
            "location": "Kumasi",
            "latitude": 6.7146,
            "longitude": -1.5904,
            "elevation": 942
        },
        {
            "icao_code": "DGLE",
            "name": "Tamale Airport",
            "location": "Tamale",
            "latitude": 9.5572,
            "longitude": -0.8632,
            "elevation": 553
        },
        {
            "icao_code": "DGTK",
            "name": "Sunyani Airport",
            "location": "Sunyani",
            "latitude": 7.3619,
            "longitude": -2.3289,
            "elevation": 1014
        },
        {
            "icao_code": "DGLW",
            "name": "Wa Airport",
            "location": "Wa",
            "latitude": 10.0825,
            "longitude": -2.5078,
            "elevation": 1060
        }
    ]
    
    for station_data in stations:
        existing = db.query(Station).filter(Station.icao_code == station_data["icao_code"]).first()
        if not existing:
            station = Station(**station_data)
            db.add(station)
            print(f"Created station: {station_data['name']} ({station_data['icao_code']})")
    
    db.commit()


def seed_admin_user(db: Session):
    """Create default admin user"""
    admin_email = "admin@aerometgh.com"
    existing = db.query(User).filter(User.email == admin_email).first()
    
    if not existing:
        admin = User(
            email=admin_email,
            username="admin",
            full_name="System Administrator",
            hashed_password=get_password_hash("admin123"),
            role=UserRole.ADMIN,
            is_active=True
        )
        db.add(admin)
        db.commit()
        print(f"Created admin user: {admin_email} (password: admin123)")
        print("⚠️  PLEASE CHANGE THE DEFAULT PASSWORD IN PRODUCTION!")
    else:
        print("Admin user already exists")


def main():
    """Run all seed functions"""
    print("Starting database seeding...")
    
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create session
    db = SessionLocal()
    
    try:
        seed_stations(db)
        seed_admin_user(db)
        print("\n✅ Database seeding completed successfully!")
    except Exception as e:
        print(f"\n❌ Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
