from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

ORACLE_USER = "math_user"
ORACLE_PASSWORD = "math_pass"
ORACLE_HOST = "localhost"
ORACLE_PORT = 31521
ORACLE_SERVICE = "XEPDB1"

SQLALCHEMY_DATABASE_URL = (
    f"oracle+oracledb://{ORACLE_USER}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/?service_name={ORACLE_SERVICE}"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
