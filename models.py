from sqlalchemy.ext.hybrid import hybrid_property
from config import db, bcrypt
from datetime import date



class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    _password_hash = db.Column(db.String, nullable=False)


    posts=db.relationship("Post",back_populates="user",cascade=("all,delete-orphan"))


    @hybrid_property
    def password_hash(self):
        raise AttributeError("Password hash cannot be accessed.")

    @password_hash.setter
    def password_hash(self, password):
        self._password_hash = bcrypt.generate_password_hash(password.encode("utf-8")).decode("utf-8")

    def authenticate(self, password):
        return bcrypt.check_password_hash(self._password_hash, password.encode("utf-8"))

    def __repr__(self):
        return f"User {self.username}, ID {self.id}"


class Post(db.Model):
    __tablename__="posts"

    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(150),nullable=False)
    content=db.Column(db.String(),nullable=False)
    created_at=db.Column(db.Date(),nullable=False,default=date.today)

    user_id=db.Column(db.Integer,db.ForeignKey("users.id",ondelete="CASCADE"),nullable=False)

    user=db.relationship("User",back_populates="posts")

    def __repr__(self):
        return f"Post {self.title}, ID {self.id}"

