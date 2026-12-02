"""The shop: a Flask application built by a factory."""

import os

from flask import Flask

from . import db, views


def create_app():
    # The instance folder holds the files the shop keeps, its database
    # among them. Under Muru it is the data directory Muru gives the
    # application, MURU_DATA_DIR, kept between runs and releases and
    # never in the project.
    app = Flask(__name__, instance_path=os.environ.get("MURU_DATA_DIR"))
    os.makedirs(app.instance_path, exist_ok=True)

    # Settings from FLASK_ environment variables, such as
    # FLASK_PROPAGATE_EXCEPTIONS, then the database in the instance folder.
    app.config.from_prefixed_env()
    app.config.setdefault("DATABASE", os.path.join(app.instance_path, "shop.db"))

    db.init_app(app)
    app.register_blueprint(views.bp)

    app.logger.info("application built in process %d", os.getpid())

    return app
