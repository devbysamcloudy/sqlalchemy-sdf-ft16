from flask import Flask, jsonify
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
# Update book
# Delete book

if __name__ == "__main__":
    app.run(port=5000, debug=True)