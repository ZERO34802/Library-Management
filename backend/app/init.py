# from flask import Flask, render_template, jsonify, make_response, request
# from flask_security import auth_token_required, roles_accepted, current_user, verify_password
# from flask_security import Security, SQLAlchemyUserDatastore
# from database import db
# from models import User
# # from app_security import security, user_datastore
# from werkzeug.security import check_password_hash, generate_password_hash
# from config import LocalDevelopmentConfig
# from customUserDataStore import CustomUserDatastore

# app = Flask(__name__)
# user_datastore = CustomUserDatastore(db, User)
# app.config.from_object(LocalDevelopmentConfig)
# # app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
# security = Security()
# # app.config['SECRET_KEY'] = 'super-secret'
# # app.config['SECURITY_TOKEN_AUTHENTICATION_HEADER'] = 'Authorization'

# # db = sqlalchemy(app)
# db.init_app(app)

# security.init_app(app, user_datastore)

# # from database.models import User, Role
# # role1 = Role(name='admin')
# # db.session.add(role1)
# # db.session.commit()

# with app.app_context():
#     db.drop_all()
#     db.create_all()
    
#     # section = Section(section_name="Section 1", section_description="Section 1")
#     # db.session.add(section)

#     # user_datastore.find_or_create_role(name='librarian')
#     # user_datastore.find_or_create_role(name='user')
#     # db.session.commit()

#     # if not user_datastore.find_user(email='librarian@gmail.com'):
#     #     user_datastore.create_user(email='librarian@gmail.com', password='password', roles=['librarian','user'])
#     #     db.session.commit()
    
#     if not user_datastore.find_user(email="librarian@gmail.com"):
#         user_datastore.create_user(username="librarian",email="librarian@gmail.com",password=generate_password_hash("librpass"),role="librarian")
#         db.session.commit()


#     # if not user_datastore.find_user(email="user1@gmail.com"):
#     #     user_datastore.create_user(
#     #         name="User 1",
#     #         email="user1@gmail.com", password=generate_password_hash("pass123"), roles=["user"])
#     #     db.session.commit()


#     # if not user_datastore.find_user(email="user2@gmail.com"):
#     #     user_datastore.create_user(
#     #         name="User 2",
#     #         email="user2@gmail.com", password=generate_password_hash("pass123"), roles=["user"])
#     #     db.session.commit()
        
#     # db.session.commit()




# if __name__ == '__main__':
#     app.run(debug=True)

from werkzeug.security import generate_password_hash
from app.models import User
from app.database import db
import uuid

def create_librarian():
    librarian = User.query.filter_by(username='librarian').first()
    if not librarian:
        # Create the librarian user
        librarian = User(
            username='librarian',
            email='librarian@example.com',
            password=generate_password_hash('librarian-password'),  # Hash the password
            role='librarian',
            fs_uniquifier=str(uuid.uuid4()) 
        )
        db.session.add(librarian)
        db.session.commit()
