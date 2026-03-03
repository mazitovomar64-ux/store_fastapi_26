from sentry_sdk.session import Session
from sqlalchemy.engine import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base



DB_URL = 'postgresql://postgres:adminadmin@localhost/wild_store_26'



engine  = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()