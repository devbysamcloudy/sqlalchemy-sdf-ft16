from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData

metadata = MetaData()
db = SQLAlchemy(metadata=metadata)

class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    # Removed: author = db.Column(db.String) 
    # (The backref "author" in the Author model handles this automatically)
    
    # FIXED: points to "authors.id" (tablename.column)
    author_Id = db.Column(db.Integer, db.ForeignKey("authors.id"))
    price = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author.name if self.author else None,
            "author_Id": self.author_Id,
            "price": self.price
        }

    def __repr__(self):
        return f"Book(title={self.title}, author_id={self.author_Id}, price={self.price})"

class Author(db.Model):
     # FIXED: Corrected from __tablename___ to __tablename__
     __tablename__ = "authors"
     id = db.Column(db.Integer, primary_key=True)
     name = db.Column(db.String)

     # This creates a virtual "author" attribute on the Book model
     books = db.relationship("Book", backref="author")

     def to_dict(self):
         return {
             "id": self.id,
             "name": self.name,
             "books": [book.title for book in self.books]
         }
     
     def __repr__(self):
         return f"Author(name={self.name})"
