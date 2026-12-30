from app import db
from datetime import datetime, timezone


class Category(db.Model):
    __tablename__ = 'categories'

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(80), nullable=False, unique=True)
    slug       = db.Column(db.String(100), nullable=False, unique=True)
    color      = db.Column(db.String(10), default='#6366f1')
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    posts = db.relationship('Post', backref='category', lazy='dynamic')

    def __repr__(self):
        return f'<Category {self.name}>'

    @property
    def post_count(self):
        return self.posts.filter_by(published=True).count()
