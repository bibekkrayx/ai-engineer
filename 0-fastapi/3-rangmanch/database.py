from sqlmodel import create_engine, SQLModel, Session

DATABASE_URL = "sqlite:///rangmanch.db"

engine = create_engine(DATABASE_URL, echo=True)

def create_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    """Give database connection per request"""
    with Session(engine) as session:
        yield session