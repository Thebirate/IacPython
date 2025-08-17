import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Book

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./books.db")

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_book(db, title, author):
    book = Book(title=title, author=author)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book

def get_all_books(db):
    return db.query(Book).all()

def get_book_by_id(db, book_id):
    return db.query(Book).filter(Book.id == book_id).first()

def get_book_by_title(db, title):
    return db.query(Book).filter(Book.title == title).first()

def update_book(db, book_id, title, author):
    book = get_book_by_id(db, book_id)
    if book:
        if title:
            book.title = title
        if author:
            book.author = author
        db.commit()
        db.refresh(book)
    return book

def delete_book(db, book_id):
    book = get_book_by_id(db, book_id)
    if book:
        db.delete(book)
        db.commit()
    return book