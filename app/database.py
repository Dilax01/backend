from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# இங்கே 'dilax' இடத்துல உங்க Postgres username மற்றும் password கொடுங்க
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@localhost/docker_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# DB Session-ஐ மேனேஜ் பண்ண உதவும் Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
