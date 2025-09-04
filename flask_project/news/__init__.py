from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask import Flask


app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://postgres:admin@127.0.0.1/news'
UPLOAD_FOLDER = 'static/images'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['SECRET_KEY'] = 'Very Secret Key'
db = SQLAlchemy()
db.init_app(app)
migrate = Migrate(app, db)
