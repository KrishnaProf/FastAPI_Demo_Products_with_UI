from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


db_host = "localhost"
db_port= 5432
db_user = 'postgres'
db_password = 'postgres'

db_url : str = F'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/Inventory'

engine = create_engine(db_url)

session = sessionmaker(bind=engine, autoflush=False)

