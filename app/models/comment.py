from app import db
from datetime import datetime, timezone


class Comment(db.Model):
    __tablename__ = 'comments'

    id         = db.Column(db.Integer, primary_key=True)
    author     = db.Column(db.String(100), nullable=False)
    email      = db.Column(db.String(150), nullable=False)
    body       = db.Column(db.Text, nullable=False)
    approved   = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    post_id    = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False)

    def __repr__(self):
        return f'<Comment by {self.author}>'
