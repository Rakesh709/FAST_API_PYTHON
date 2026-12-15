from sqlmodel import SQLModel, Session, create_engine


DATABASE_URL="sqlite:///rangmanch.db"

engine= create_engine(DATABASE_URL, echo=True)

def create_tables():
    """Create all table defined by SQLModel class"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """ Dependency that provided a database session per reuest"""
    with Session(engine) as session:
        yield session

