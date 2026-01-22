from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

username = "root"
password = "Ashishdd%4019"  # actual password : Ashishdd@19 but, @ acts as a separator so (%40)

db_url = f"mysql+pymysql://{username}:{password}@localhost:3306/fastApi"

# pool_pre_ping  tells SQLAlchemy to check whether a DB connection is still alive before using it.
engine = create_engine(db_url, pool_pre_ping=True,)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)