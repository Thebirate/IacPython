from sqlalchemy.orm import Session

from . import models


def get_book_by_id(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def get_book_by_title(db: Session, title: str):
    return db.query(models.Book).filter(models.Book.title == title).first()


def get_all_books(db: Session):
    return db.query(models.Book).all()


def create_book(db: Session, book: models.Book):
    db_book = models.Book(
        title=book.title,
        author=book.author,
        year_published=book.year_published,
        genre=book.genre,
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def update_book_by_id(db: Session, book_id: int, book: models.Book):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book:
        db_book.title = book.title
        db_book.author = book.author
        db_book.year_published = book.year_published
        db_book.genre = book.genre
        db.commit()
        db.refresh(db_book)
    return db_book


def delete_book_by_id(db: Session, book_id: int):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
    return db_book
