from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.pool import StaticPool
from .config import settings

# Shared in-memory DB across threads
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

class Base(DeclarativeBase):
    pass

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

def init_db():
    from . import models
    Base.metadata.create_all(bind=engine)
    # Enable FTS5 virtual table for free-text search
    with engine.begin() as conn:
        conn.exec_driver_sql("""
            CREATE VIRTUAL TABLE IF NOT EXISTS recipes_fts USING fts5(
                name, cuisine, content='recipes', content_rowid='id'
            );
        """)
        # Triggers to keep FTS index in sync
        conn.exec_driver_sql("""
            CREATE TRIGGER IF NOT EXISTS recipes_ai AFTER INSERT ON recipes BEGIN
                INSERT INTO recipes_fts(rowid, name, cuisine) VALUES (new.id, new.name, new.cuisine);
            END;
        """)
        conn.exec_driver_sql("""
            CREATE TRIGGER IF NOT EXISTS recipes_ad AFTER DELETE ON recipes BEGIN
                INSERT INTO recipes_fts(recipes_fts, rowid, name, cuisine) VALUES('delete', old.id, old.name, old.cuisine);
            END;
        """)
        conn.exec_driver_sql("""
            CREATE TRIGGER IF NOT EXISTS recipes_au AFTER UPDATE ON recipes BEGIN
                INSERT INTO recipes_fts(recipes_fts, rowid, name, cuisine) VALUES('delete', old.id, old.name, old.cuisine);
                INSERT INTO recipes_fts(rowid, name, cuisine) VALUES (new.id, new.name, new.cuisine);
            END;
        """)