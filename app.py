from flask import Flask, jsonify, request, make_response
from models import db, Book
from flask_migrate import Migrate

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app=app)

migrate = Migrate(app, db)


@app.route("/", methods=["GET"])
def home():
    return {"message": "Welcome to the books app"}

# CRUD endpoints for Books table

# Get all books


@app.route("/books", methods=["GET"])
def get_all_books():
    books = Book.query.all()
    return [book.to_dict() for book in books]

# Get one book


@app.route("/books/<int:id>", methods=["GET"])
def get_one_book(id):
    book = Book.query.get(id)
    if not book:
        return {"Error": f"Book with id:{id} cannot be found"}, 404
    return book.to_dict()

# Create book


@app.route("/books", methods=["POST"])
def create_book():
    data = request.get_json()

    book = Book(
        title=data["title"],
        author=data["author"],
        price=data["price"]
    )

    try:
        db.session.add(book)
        db.session.commit()
        return book.to_dict(), 201
    except Exception as e:
        return {"Error": f"There was some error trying to insert the record, {e}"}

# Update book


@app.route("/books/<int:id>", methods=["PATCH"])
def update_book(id):
    book = Book.query.get(id)  # if book does not exist, book=None

    if not book:
        return {"Error": "Book not found"}, 404

    data = request.get_json()

    if "title" in data:
        book.title = data["title"]

    if "author" in data:
        book.author = data["author"]

    if "price" in data:
        book.price = data["price"]

    db.session.commit()

    res = make_response(jsonify(book.to_dict()))

    return res

# Delete book
@app.route("/books/<int:id>", methods=["DELETE"])
def delete_book(id):
    book = Book.query.get(id)  # if book does not exist, book=None

    if not book:
        return {"Error": "Book not found"}, 404
    
    try:
        db.session.delete(book)
        db.session.commit()
        return jsonify({"message": "Book deleted"})
    except Exception as e:
        return {"Error": f"There was an error deleting the book, {e}"}

if __name__ == "__main__":
    app.run(port=5000, debug=True)
