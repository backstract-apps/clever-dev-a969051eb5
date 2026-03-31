

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-db9a8778a07e4c39be4c63e73b172627-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5MzYyMjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MjcxLTYwMDEtN2YyNC05Zjg0LTEzNTYwZWJjYjNhYyJdfSwicnciOnsibnMiOlsiMDE5ZDQyNzEtNjAwMS03ZjI0LTlmODQtMTM1NjBlYmNiM2FjIl19fSwicmlkIjoiNjEzYWYyODQtZjMwNS00ZWRmLWFlOTAtOGM4ZTYwZjBhZDE2In0.YGiHJs7Jo61K-ntNtsQPtlSqpMPTqSoE-ogm75a-HGnWrgoFGKTkZ6QFSm79yJ4JdI9FnYo9fN7VCGGfLIbqAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

