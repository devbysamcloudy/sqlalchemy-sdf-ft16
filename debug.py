from app import app, db, migrate
from models import Book, Author # Import Author since we fixed the relationships

with app.app_context():
    # 1. Create a dummy author first (since Book now needs an author_id)
    author = Author(name="Tolstoy")
    db.session.add(author)
    db.session.commit()

    # 2. Uncomment these to actually save them to the DB
    book1 = Book(title="War and Peace", price=2000, author=author)
    book2 = Book(title='Dune', price=18.00, author=author)
    book3 = Book(title='1984', price=10.99, author=author)

    db.session.add_all([book1, book2, book3])
    db.session.commit()
    
    # 3. Query all books
    books = Book.query.all()
    
    # Check the first book in the list (index 0)
    if len(books) > 0:
        print(books[0].to_dict())
    else:
        print("No books found in the database.")
