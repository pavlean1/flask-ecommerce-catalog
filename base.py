# coding=utf-8
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 'db' is the name of the service in your docker-compose file
engine = create_engine('postgresql://usr:pass@localhost:5432/ecomprojekt_db')
Session = sessionmaker(bind=engine)
Base = declarative_base()