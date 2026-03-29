from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
import os
from dotenv import load_dotenv

#to load content of the .env file--secret file 
load_dotenv()


#extracting database path 
DATABASE_PATH = os.getenv("DATABASE_URL")
print(DATABASE_PATH)
engine = create_engine(DATABASE_PATH)


#testing the db connection
try:
    with engine.connect() as connection:
        print("Database connection is successful")
except Exception as e:
    print ("Db connection failed")
    print("Error:",e)


SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()