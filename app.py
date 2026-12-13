from flask import Flask
from flask_migrate import Migrate
from config import db,bcrypt
from models import User, Post


app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///auth.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
app.config["SECRECT_KEY"]="some-not-so-super-secret-key"

db.init_app(app)
bcrypt.init_app(app)

migrate=Migrate(app,db)