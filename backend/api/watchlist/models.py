from datetime import datetime

from sqlalchemy import CheckConstraint

from api import db


class Watchlist(db.Model):
    __tablename__ = 'Watchlist'
<<<<<<< HEAD
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('User.id'), nullable=False)
=======
    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    userID = db.Column(db.Integer, db.ForeignKey('User.id'), nullable=False)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

    # Relationships
    user = db.relationship('User', back_populates='watchlists')
    items = db.relationship('WatchlistItem', back_populates='watchlist', cascade='all, delete-orphan')


class WatchlistItem(db.Model):
    __tablename__ = 'WatchElement'
<<<<<<< HEAD
    id = db.Column(db.Integer, primary_key=True)
    watchlist_id = db.Column(db.Integer, db.ForeignKey('Watchlist.id'), nullable=False)
    title_id = db.Column(db.Integer, db.ForeignKey('Titles.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='planned')
    score = db.Column(db.Float)
    progress = db.Column(db.Integer, default=0)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    is_favorite = db.Column(db.Boolean, default=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
=======
    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    watchlistID = db.Column(db.Integer, db.ForeignKey('Watchlist.id'), nullable=False)
    titleID = db.Column(db.Integer, db.ForeignKey('Titles.id'), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='planned')
    score = db.Column(db.Float)
    progress = db.Column(db.Integer, default=0)
    startDate = db.Column(db.Date)
    endDate = db.Column(db.Date)
    favourite = db.Column('favourite', db.Boolean, default=False)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

    # Relationships
    watchlist = db.relationship('Watchlist', back_populates='items')
    title = db.relationship(
        'Title',
        back_populates = 'watch_elements'
    )

    __table_args__ = (
        CheckConstraint('status IN ("watching", "completed", "on_hold", "dropped", "planned")',
                        name='valid_status'),
        CheckConstraint('score IS NULL OR (score >= 1 AND score <= 10)',
                        name='valid_score'),
        CheckConstraint('progress >= 0', name='non_negative_progress'),
<<<<<<< HEAD
        db.UniqueConstraint('watchlist_id', 'title_id', name='unique_watchlist_item'),
=======
        db.UniqueConstraint('watchlistID', 'titleID', name='unique_watchlist_item'),
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
    )

    def validate(self):

        errors = []

        if self.status not in ['watching', 'completed', 'on_hold', 'dropped', 'planned']:
            errors.append("Invalid status value")

        if self.score and (self.score < 1 or self.score > 10):
            errors.append("Score must be between 1-10")

        if self.progress < 0:
            errors.append("Progress can't be negative")

<<<<<<< HEAD
        if self.start_date and self.end_date and self.start_date > self.end_date:
=======
        if self.startDate and self.endDate and self.startDate > self.endDate:
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
            errors.append("End date cannot be before start date")

        return errors

    def to_dict(self):
<<<<<<< HEAD
        return {
            'id': self.id,
            'title_id': self.title_id,
            'status': self.status,
            'score': self.score,
            'progress': self.progress,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'is_favorite': self.is_favorite,
            'notes': self.notes,
            'title': {
                'id': self.title.id,
                'name': self.title.title
            } if self.title else None
        }
=======
        from api.media.services import get_element_details_for_title
        return {
            'id': self.id,
            'titleID': self.titleID,
            'status': self.status,
            'score': self.score,
            'progress': self.progress,
            'startDate': self.startDate.isoformat() if self.startDate else None,
            'endDate': self.endDate.isoformat() if self.endDate else None,
            'favourite': self.favourite,
            'title': {
                'id': self.title.id,
                'name': self.title.title,
                'type': self.title.media_type.elementTypeName if self.title and self.title.media_type else None,
                'genres': [g.name for g in self.title.genres] if self.title else []
            } if self.title else None,
            'element_details': get_element_details_for_title(self.title) if self.title else None
        }
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
