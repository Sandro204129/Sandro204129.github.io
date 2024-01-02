from flask import Flask
from flask_sqlalchemy import SQLAlchemy

DB_NAME = 'database.db'
db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'fghfgdhdfhhdfdg'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_NAME}'
    db.init_app(app)

    from .views import views
    from website.auth import auth

    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    with app.app_context():
        db.create_all()

    return app




# def create_database(app, db):
#     if not path.exists('website/' + DB_NAME):
#         db.create_all()