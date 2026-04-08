from app import app, db
from models import Book

# context
with app.app_context():
    
    # db.create_all()

    # new_book = Book(title="War and Peace", author="Lev Tolsoy", price=2000)

    # book2 = Book(title='Dune', author='Frank Herbert', price=18.00)
    # book3 = Book(title='1984', author='George Orwell', price=10.99)

    # db.session.add_all([book2, book3])
    # db.session.commit()
    
    books = Book.query.all()
    print(books[1].to_dict())

    # Get single book
    # book = Book.query.get(3)
    # print(book)