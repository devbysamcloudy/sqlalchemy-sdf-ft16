from app import app
from models import db, Book
from faker import Faker
import random

faker = Faker()

with app.app_context():
    # db.session.query(Book).delete()
    Book.query.delete() # Delete all existing records

    for _ in range(20):
        book = Book(
            title=faker.catch_phrase(),
            author=faker.name(),
            price=round(random.uniform(1000.00, 3000.00), 2)
        )

        db.session.add(book)

    db.session.commit()
    print("Database seeded!")



    