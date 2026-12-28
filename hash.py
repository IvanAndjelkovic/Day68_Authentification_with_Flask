from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from main import app, db, User


hash_method="pbkdf2:sha256"
def change_pass_to_hasch():
    with app.app_context():
        users = db.session.execute(db.select(User).order_by(User.id)).scalars().all()
        password_by_id = {}

        for user in users:
            if user.password and not user.password.startswith(hash_method):
                user.password=generate_password_hash(user.password, method=hash_method, salt_length=8)

                password_by_id [user.id]=user.password
        db.session.commit()
        return password_by_id

        



        # return {
        #     user.id: generate_password_hash(user.password, method='pbkdf2:sha256', salt_length=8)for user in users
        # }
def check_pass():
    with app.app_context():
            users = db.session.execute(db.select(User).order_by(User.id)).scalars().all()
    return {
         user.id: user.password for user in users
    }



dict=check_pass()
print(dict)