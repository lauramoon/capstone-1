import os
from flask import Flask
from flask_debugtoolbar import DebugToolbarExtension
from models.model import db, connect_db


CURR_USER_KEY = "curr_user"

app = Flask(__name__)

# Get DB_URI from environ variable (useful for production/testing) or,
# if not set there, use development local db.
database_url = os.environ.get('DATABASE_URL', 'postgresql:///plant_quizzes')
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)
app.config['SQLALCHEMY_DATABASE_URI'] = database_url

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ECHO'] = False
app.config['DEBUG_TB_INTERCEPT_REDIRECTS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', "plantsecretsaresecret")
toolbar = DebugToolbarExtension(app)

connect_db(app)

import routes.user_routes
import routes.quiz_routes
import routes.plant_routes
import routes.site_routes
