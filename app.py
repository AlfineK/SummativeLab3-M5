from flask import Flask,request,session,jsonify
from flask_migrate import Migrate
from config import db,bcrypt
from models import User, Post
from flask_restful import Api,Resource
from schemas import UserSchema,PostSchema


app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///auth.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
app.config["SECRET_KEY"] = "some-super-secret-key"

db.init_app(app)
bcrypt.init_app(app)

migrate=Migrate(app,db)

api=Api(app)




@app.before_request
def check_if_logged_in():
    if request.endpoint == "login" or request.endpoint == "home":
        return

    if request.endpoint == "signup":
        return

    if not session.get("user_id"):
        return jsonify({"error": "Unauthorized"}), 401

class Home(Resource):
    def get(self):
        return {"Message":"welcome to my Api"}


class Signup(Resource):
    def post(self):
        data=request.get_json(silent=True)or {}
        username=data.get("username")
        email=data.get("email")
        password=data.get("password")

        if not username or not email or not password:
            return {"error": "Username, email and password are required."}, 400
        
        existing_user=User.query.filter(
            (User.username==username) |
            (User.email==email)
        ).first()

        if existing_user:
            return {"error": "Username or email already exists."}, 409

        user=User(username=username,email=email)
        user.password_hash=password

        db.session.add(user)
        db.session.commit()

        session["user_id"]=user.id

        return UserSchema().dump(user),201

class Users(Resource):
    def get(self):
        users=User.query.all()

        if not users:
            return {"Message":"Users table is empty"},200

        return UserSchema(many=True).dump(users),200

class UserById(Resource):
    def get(self,id):
        user=User.query.get(id)

        if user is None:
            return {"error": "User not found"}, 404

        return UserSchema().dump(user), 200

    def patch(self,id):
            user=User.query.get(id)
    
            if user is None:
                return {"error":"User not found"},404
    
            if user.id !=session.get("user_id"):
                return {"error":"You can only update your own account"},403
    
            data=request.get_json(silent=True) or {}
    
            if "username" in data:
                existing_username=User.query.filter_by(username=(data["username"])).first()
                if existing_username and existing_username.id !=user.id:
                    return {"error":"Username already taken"}
                user.username=data["username"]


            if "email" in data:
                existing_email=User.query.filter_by(email=(data["email"])).first()
                if existing_email and existing_email.id !=user.id:
                    return {"error":"Username already taken"}
                user.email=data["email"]

            if "password" in data:
                user.password_hash = data["password"]
    
            db.session.commit()
    
            return PostSchema().dump(user),200

    def delete(self,id):
        user=User.query.get(id)

        if user is None:
            return {"error":"User not found"},404

        if user.id != session.get("user_id"):
            return {"error":"You can only delete your own account"},403

        db.session.delete(user)
        db.session.commit()

        session.clear()

        return {"message":"user accout deleted successfully"},200


class Login(Resource):
    def post(self):
        data=request.get_json(silent=True) or {}
        username=data.get("username")
        password=data.get("password")

        if not username or not password:
            return {"error": "Username and password are required."}, 400

        user=User.query.filter_by(username=username).first()

        if user and user.authenticate(password):
            session.clear()
            session["user_id"]=user.id

            return {
                "message": "Login successful.",
                "user": UserSchema().dump(user)
            }, 200
        
        return {"error": "Invalid username or password"}, 401
    

class Logout(Resource):
    def delete(self):
        session.clear()

        return {"message": "Successfully logged out"}, 200

class Me(Resource):
    def get(self):
        user_id = session.get("user_id")
        user = User.query.filter_by(id=user_id).first()

        if user is None:
            return {"error": "User not found"}, 404

        return UserSchema().dump(user), 200


class Posts(Resource):
    def get(self):
        posts=Post.query.all()

        if not posts:
            return {"Message":"Posts table is empty"},200

        return PostSchema(many=True).dump(posts),200

    def post(self):
        data=request.get_json(silent=True) or {}

        title=data.get("title")
        content=data.get("content")

        if not title or not content:
            return {"Message":"Title and content are required"},400

        new_post=Post(
            title=title,
            content=content,
            user_id=session.get("user_id")
        )

        db.session.add(new_post)
        db.session.commit()

        return PostSchema().dump(new_post),201

class PostById(Resource):
    def get(self,id):
        post=Post.query.get(id)

        if post is None:
            return {"error":"Post not found"},404

        return PostSchema().dump(post),200

    def patch(self,id):
        post=Post.query.get(id)

        if post is None:
            return {"error":"Post not found"},404

        if post.user_id !=session.get("user_id"):
            return {"error":"You can only edit your own posts"},403

        data=request.get_json(silent=True) or {}

        if "title" in data:
            post.title=data["title"]
        if "content" in data:
            post.content=data["content"]

        db.session.commit()

        return PostSchema().dump(post),200

    def delete(self,id):
        post=Post.query.get(id)

        if not post:
            return {"error":"Post not found"},404

        if post.user_id !=session.get("user_id"):
            return {"message":"You can only delete your own post"},403

        db.session.delete(post)
        db.session.commit()

        return {"message":"post deleted successfully"},200

    

        
        
api.add_resource(Home,"/","/home" ,endpoint="home")
api.add_resource(Signup,"/signup",endpoint="signup")
api.add_resource(Login,"/login",endpoint="login")
api.add_resource(Logout,"/logout",endpoint="logout")
api.add_resource(Me,"/me",endpoint="me")
api.add_resource(Users,"/users",endpoint="users")
api.add_resource(UserById,"/users/<int:id>",endpoint="user_by_id")
api.add_resource(Posts,"/posts",endpoint="posts")
api.add_resource(PostById,"/posts/<int:id>",endpoint="post_by_id")


if __name__==("__main__"):
    app.run(port=5000,debug=True)