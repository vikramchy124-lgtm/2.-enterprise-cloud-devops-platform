from flask import Flask
from app.config import Config
from app.extensions import db, migrate
from app.routes.health import health_bp
from app.models.task import Task
from app.routes.tasks import tasks_bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(health_bp, url_prefix="/api")
    app.register_blueprint(tasks_bp, url_prefix="/api")

    return app
