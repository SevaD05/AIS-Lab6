from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Путь к корневой папке проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Путь к базе данных
DATABASE_URL = f"sqlite:///{(BASE_DIR / 'data' / 'phrases.db').as_posix()}"


# Создание подключения
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# Фабрика сессий
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Базовый класс моделей
Base = declarative_base()


# Зависимость для получения сессии базы данных
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()