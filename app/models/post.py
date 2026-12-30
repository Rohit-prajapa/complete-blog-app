from app import db
from datetime import datetime, timezone

# Many-to-many join table
post_tags = db.Table(
    'post_tags',
    db.Column('post_id', db.Integer, db.ForeignKey('posts.id'), primary_key=True),
    db.Column('tag_id',  db.Integer, db.ForeignKey('tags.id'),  primary_key=True),
)


class Post(db.Model):
    __tablename__ = 'posts'

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(200), nullable=False)
    slug        = db.Column(db.String(220), nullable=False, unique=True, index=True)
    summary     = db.Column(db.Text, nullable=True)
    content     = db.Column(db.Text, nullable=False)          # raw Markdown
    cover_image = db.Column(db.String(300), nullable=True)
    published   = db.Column(db.Boolean, default=False, index=True)
    featured    = db.Column(db.Boolean, default=False)
    views       = db.Column(db.Integer, default=0)
    read_time   = db.Column(db.Integer, default=1)            # minutes

    created_at  = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), index=True)
    updated_at  = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                            onupdate=lambda: datetime.now(timezone.utc))
    published_at = db.Column(db.DateTime, nullable=True)

    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)
    tags        = db.relationship('Tag', secondary=post_tags, backref='posts', lazy='subquery')
    comments    = db.relationship('Comment', backref='post', lazy='dynamic',
                                  cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Post {self.title}>'

    def increment_views(self):
        self.views += 1
        db.session.commit()

    @property
    def tag_names(self):
        return [t.name for t in self.tags]

    @property
    def comment_count(self):
        return self.comments.filter_by(approved=True).count()

    @staticmethod
    def calculate_read_time(text: str) -> int:
        words = len(text.split())
        minutes = max(1, round(words / 200))
        return minutes
