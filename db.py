from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Свій рядок з сайту Neon:
DATABASE_URL = "postgresql://neondb_owner:npg_H6hySxtm8wFK@ep-raspy-unit-ab5b6cj2.eu-west-2.aws.neon.tech/neondb?sslmode=require"

engine = create_engine(DATABASE_URL)
DBSession = sessionmaker(bind=engine)
session = DBSession()

Base = declarative_base()