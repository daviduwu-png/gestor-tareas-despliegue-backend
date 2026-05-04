import os
from flask import Flask
from dotenv import load_dotenv
from .extensions import db, cors
from .routes.tasks import tasks_bp

load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)

    
    database_url = os.getenv("DATABASE_URL", "sqlite:///dev.db")
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    cors.init_app(
        app,
        resources={
            r"/api/*": {
                "origins": os.getenv("ALLOWED_ORIGINS", "http://localhost:4321").split(",")
            }
        },
    )

    app.register_blueprint(tasks_bp)

    with app.app_context():
        db.create_all()

    return app
