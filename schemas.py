from marshmallow import fields,Schema,validate
from models import User,Post


class PostSchema(Schema):
    id=fields.Integer(dump_only=True)
    title=fields.String(required=True,validate=validate.Length(min=1,max=150))
    content=fields.String(required=True,validate=validate.Length(min=1))
    created_at=fields.Date(dump_only=True)
    user_id=fields.Integer(dump_only=True)



class UserSchema(Schema):
    id=fields.Integer(dump_only=True)
    username=fields.String(required=True,validate=validate.Length(min=3,max=80))
    email=fields.String(required=True,validate=validate.Length(max=120))
    password=fields.String(required=True,load_only=True,validate=validate.Length(min=8))

    posts=fields.List(fields.Nested(PostSchema))