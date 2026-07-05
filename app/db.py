from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker



db_url = "mysql+pymysql://root:123456@localhost:3306/fastapitask"
engine = create_engine(db_url)
session = sessionmaker(bind=engine, autoflush=False, autocommit= False)