# custom_user_datastore.py
from flask_security.datastore import SQLAlchemyUserDatastore
from flask_security.utils import hash_password

class CustomUserDatastore(SQLAlchemyUserDatastore):
    def __init__(self, db, user_model):
        super().__init__(db, user_model, None)

    def create_user(self, **kwargs):
        if 'password' in kwargs:
            kwargs['password'] = hash_password(kwargs['password'])
        return super().create_user(**kwargs)

    def find_user(self, **kwargs):
        return self.user_model.query.filter_by(**kwargs).first()

    def find_role(self, role):
        return None  # Since roles are not used
