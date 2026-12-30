import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()


def create_app():
    app = Flask(__name__, instance_relative_config=True)

    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'fallback-dev-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL', 'sqlite:///blog.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['WTF_CSRF_ENABLED'] = True

    # Ensure instance folder exists
    os.makedirs(app.instance_path, exist_ok=True)

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    # Register blueprints
    from app.routes.blog import blog_bp
    from app.routes.admin import admin_bp
    from app.routes.api import api_bp

    app.register_blueprint(blog_bp)
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(api_bp, url_prefix='/api')

    # Register template filters
    from app.utils import register_filters
    register_filters(app)

    # Register template globals
    from markupsafe import Markup
    from flask_wtf.csrf import generate_csrf

    @app.template_global()
    def csrf_token_input():
        return Markup(f'<input type="hidden" name="csrf_token" value="{generate_csrf()}">')

    # Create tables
    with app.app_context():
        db.create_all()
        _seed_defaults()

    return app


def _seed_defaults():
    """Seed default categories if DB is fresh."""
    from app.models import Category
    if Category.query.count() == 0:
        defaults = [
            Category(name='Technology', slug='technology', color='#6366f1'),
            Category(name='Design',     slug='design',     color='#f59e0b'),
            Category(name='Lifestyle',  slug='lifestyle',  color='#10b981'),
            Category(name='Travel',     slug='travel',     color='#3b82f6'),
            Category(name='Science',    slug='science',    color='#ec4899'),
        ]
        from app import db as _db
        _db.session.add_all(defaults)
        _db.session.commit()
