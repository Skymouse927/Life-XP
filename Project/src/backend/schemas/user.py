from marshmallow import Schema, fields, validate, validates, ValidationError

class UserSignupSchema(Schema):
    username = fields.Str(required=True, validate=validate.Length(min=3, max=80))
    password = fields.Str(required=True, validate=validate.Length(min=6))
    
    @validates('username')
    def validate_username(self, value):
        if not value.isalnum():
            raise ValidationError("Username must be alphanumeric")

class UserLoginSchema(Schema):
    username = fields.Str(required=True)
    password = fields.Str(required=True)

class UserResponseSchema(Schema):
    id = fields.Int()
    username = fields.Str()
    xp = fields.Int()
    level = fields.Int()
    created_at = fields.DateTime()

class UserUpdateSchema(Schema):
    xp = fields.Int()
