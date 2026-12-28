from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker
from partner.core.config import settings

#Create the database engine
engine = create_engine(settings.DATABASE_URL , pool_pre_ping = True)

#Create a session factory 
SessionLocal = sessionmaker(autocommit = False , autoflush = False , bind = engine )

#Database Dependency to be used for application routes
def get_db():
    """ Dependency to get a database session for each request """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


