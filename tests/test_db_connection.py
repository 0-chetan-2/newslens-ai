from sqlalchemy import create_engine, text

from app.database.config import DatabaseConfig

engine = create_engine(DatabaseConfig.DATABASE_URL)

with engine.connect() as connection:
    result = connection.execute(text("SELECT version();"))

    print(result.scalar())