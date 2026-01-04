#DELETES ALL DATA FROM THE DATABASE
from base import engine, Base
import models  # This is CRITICAL so Base knows which tables to drop

print("Connecting to Docker database to drop tables...")
try:
    # This command sends 'DROP TABLE' for every model defined
    Base.metadata.drop_all(engine)
    print("Successfully deleted all tables and data.")
except Exception as e:
    print(f"An error occurred: {e}")
