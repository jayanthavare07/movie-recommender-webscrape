from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from .config import DB_PATH

def get_engine() -> Engine:
    url = f"sqlite:///{DB_PATH}"
    engine = create_engine(url, echo=False, future=True)
    return engine

SCHEMA_SQL = '''
CREATE TABLE IF NOT EXISTS movies (
    movie_id TEXT PRIMARY KEY,
    title TEXT,
    year INTEGER,
    genres TEXT,
    rating REAL,
    summary TEXT,
    url TEXT
);
CREATE TABLE IF NOT EXISTS cast (
    movie_id TEXT,
    actor_name TEXT,
    role TEXT
);
'''

def init_db():
    engine = get_engine()
    with engine.connect() as con:
        for stmt in SCHEMA_SQL.strip().split(';'):
            s = stmt.strip()
            if s:
                con.execute(text(s))
        con.commit()
    return engine
