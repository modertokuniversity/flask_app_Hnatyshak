from datetime import datetime

from app import db
from sqlalchemy import Enum


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False)
    posted = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    category = db.Column(
        Enum("news", "publication", "tech", "other", name="post_category"),
        default="other",
        nullable=False,
    )
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    author = db.Column(db.String(20), default="Anonymous", nullable=False)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Post {self.id} {self.title!r}>"
