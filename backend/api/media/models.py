from api.common.database import db
from sqlalchemy.orm import relationship
from api.watchlist.models import WatchlistItem

class Genre(db.Model):
    __tablename__ = 'Genre'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255))
<<<<<<< HEAD
    books = relationship('Book', back_populates='genre')
    movies = relationship('Movie', back_populates='genre')
    shows = relationship('Show', back_populates='genre')

=======

    titles = db.relationship('Title', secondary='TitleGenre', back_populates='genres')

class TitleGenre(db.Model):
    __tablename__ = 'TitleGenre'
    genreID = db.Column(db.Integer, db.ForeignKey('Genre.id'), primary_key=True)
    titleID = db.Column(db.Integer, db.ForeignKey('Titles.id'), primary_key=True)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Franchise(db.Model):
    __tablename__ = 'Franchise'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
    publisher = db.Column(db.String(255))
<<<<<<< HEAD
    synopsis = db.Column(db.String(255))
=======
    synopsis = db.Column(db.Text)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

    # Relationships
    books = relationship('Book', back_populates='franchise')
    movies = relationship('Movie', back_populates='franchise')
    shows = relationship('Show', back_populates='franchise')


class Publisher(db.Model):
    __tablename__ = 'Publisher'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(255))

    # Relationships
    books = relationship('Book', back_populates='publisher')
    movies = relationship('Movie', back_populates='publisher')
    shows = relationship('Show', back_populates='publisher')


class Type(db.Model):
    __tablename__ = 'Type'
<<<<<<< HEAD
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
=======
    typeID = db.Column(db.Integer, primary_key=True, autoincrement=True)
    elementTypeName = db.Column('elementTypeName', db.String(255))
    id = db.Column(db.Integer)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

    # Relationships
    books = relationship('Book', back_populates='media_type')
    movies = relationship('Movie', back_populates='media_type')
    episodes = relationship('Episode', back_populates='media_type')
    titles = relationship('Title', back_populates='media_type')


class Title(db.Model):
    __tablename__ = 'Titles'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
<<<<<<< HEAD
    elementType = db.Column(db.Integer, db.ForeignKey('Type.id'))

    # Relationships
    media_type = relationship('Type', back_populates='titles')
=======
    elementType = db.Column(db.Integer, db.ForeignKey('Type.typeID'))

    # Relationships
    media_type = relationship('Type', back_populates='titles')
    genres = relationship('Genre', secondary='TitleGenre', back_populates='titles')
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
    watch_elements = relationship(
        WatchlistItem,
        back_populates = 'title',
        cascade = 'all, delete-orphan'
    )
    topics = relationship('Topic', back_populates='title')
    crew = relationship('Crew', back_populates='title')

<<<<<<< HEAD
=======
    @property
    def genre_names(self):
        return [genre.name for genre in self.genres]

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'elementType': self.elementType,
            'media_type': self.media_type.elementTypeName if self.media_type else None,
            'genres': self.genre_names,
        }

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Book(db.Model):
    __tablename__ = 'Book'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
<<<<<<< HEAD
    typeID = db.Column(db.Integer, db.ForeignKey('Type.id'))
    genreID = db.Column(db.Integer, db.ForeignKey('Genre.id'))
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'))
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.String(255))
    publishDate = db.Column(db.Date)

    # Relationships
    media_type = relationship('Type', back_populates='books')
    genre = relationship('Genre', back_populates='books')
    franchise = relationship('Franchise', back_populates='books')
    publisher = relationship('Publisher', back_populates='books')

=======
    typeID = db.Column(db.Integer, db.ForeignKey('Type.typeID'))
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'), nullable=True)
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.Text)
    publishDate = db.Column(db.Date)
    isbnID = db.Column(db.String(20))
    goodreadsID = db.Column(db.String(20))
    pages = db.Column(db.Integer)
    imgURL = db.Column(db.String(500))

    # Relationships
    media_type = relationship('Type', back_populates='books')
    franchise = relationship('Franchise', back_populates='books')
    publisher = relationship('Publisher', back_populates='books')

    @property
    def genres(self):
        return list({
            genre
            for title in self.media_type.titles
            for genre in title.genres
        })

    @property
    def crew(self):
        crew_set = set()
        for title in self.media_type.titles:
            crew_set.update(title.crew)
        return [{
            'job': member.job.title,
            'worker': member.job.worker.name
        } for member in crew_set]

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'type': 'Book',
            'typeID': self.typeID,
            'franchise': self.franchise.title if self.franchise else None,
            'franchiseID': self.franchiseID,
            'publisher': self.publisher.name if self.publisher else None,
            'publisherID': self.publisherID,
            'ageRating': self.ageRating,
            'synopsis': self.synopsis,
            'publishDate': self.publishDate.isoformat() if self.publishDate else None,
            'isbnID': self.isbnID,
            'goodreadsID': self.goodreadsID,
            'pages': self.pages,
            'imgURL': self.imgURL,
            'genres': [g.name for g in self.genres],
            'crew': self.crew,
        }

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Movie(db.Model):
    __tablename__ = 'Movie'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
<<<<<<< HEAD
    typeID = db.Column(db.Integer, db.ForeignKey('Type.id'))
    genreID = db.Column(db.Integer, db.ForeignKey('Genre.id'))
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'))
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.String(255))
    publishDate = db.Column(db.Date)

    # Relationships
    media_type = relationship('Type', back_populates='movies')
    genre = relationship('Genre', back_populates='movies')
    franchise = relationship('Franchise', back_populates='movies')
    publisher = relationship('Publisher', back_populates='movies')

=======
    typeID = db.Column(db.Integer, db.ForeignKey('Type.typeID'))
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'))
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.Text)
    publishDate = db.Column(db.Date)
    imdbID = db.Column(db.String(16))
    imgURL = db.Column(db.String(500))
    duration = db.Column(db.Integer)
    # Relationships
    media_type = relationship('Type', back_populates='movies')
    franchise = relationship('Franchise', back_populates='movies')
    publisher = relationship('Publisher', back_populates='movies')

    @property
    def genres(self):
        return list({
            genre
            for title in self.media_type.titles
            for genre in title.genres
        })

    @property
    def crew(self):
        crew_set = set()
        for title in self.media_type.titles:
            crew_set.update(title.crew)
        return [{
            'job': member.job.title,
            'worker': member.job.worker.name
        } for member in crew_set]

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'type': 'Movie',
            'typeID': self.typeID,
            'franchise': self.franchise.title if self.franchise else None,
            'franchiseID': self.franchiseID,
            'publisher': self.publisher.name if self.publisher else None,
            'publisherID': self.publisherID,
            'ageRating': self.ageRating,
            'synopsis': self.synopsis,
            'publishDate': self.publishDate.isoformat() if self.publishDate else None,
            'imdbID': self.imdbID,
            'imgURL': self.imgURL,
            'genres': [g.name for g in self.genres],
            'crew': self.crew,
        }

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Show(db.Model):
    __tablename__ = 'Show'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
<<<<<<< HEAD
    genreID = db.Column(db.Integer, db.ForeignKey('Genre.id'))
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'))
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.String(255))

    # Relationships
    genre = relationship('Genre', back_populates='shows')
=======
    franchiseID = db.Column(db.Integer, db.ForeignKey('Franchise.id'))
    publisherID = db.Column(db.Integer, db.ForeignKey('Publisher.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.Text)
    imdbID = db.Column(db.Integer)
    imgURL= db.Column(db.String(500))

    # Relationships
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
    franchise = relationship('Franchise', back_populates='shows')
    publisher = relationship('Publisher', back_populates='shows')
    seasons = relationship('Season', back_populates='show')

<<<<<<< HEAD
=======
    @property
    def genres(self):
        genre_set = set()
        for season in self.seasons:
            for episode in season.episodes:
                genre_set.update(episode.genres)
        return list(genre_set)

    @property
    def crew(self):
        crew_set = set()
        for season in self.seasons:
            for episode in season.episodes:
                crew_set.update(episode.crew)
        return list(crew_set)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'type': 'Show',
            'franchise': self.franchise.title if self.franchise else None,
            'franchiseID': self.franchiseID,
            'publisher': self.publisher.name if self.publisher else None,
            'publisherID': self.publisherID,
            'ageRating': self.ageRating,
            'synopsis': self.synopsis,
            'imdbID': self.imdbID,
            'imgURL': self.imgURL,
            'genres': [g.name for g in self.genres],
            'crew': [c for c in self.crew],  # crew poate conține dicturi sau obiecte, vezi cum vrei să serialiezi
            'seasons': [season.id for season in self.seasons],
            # sau serializare completă cu .to_dict() dacă vrei detalii
        }

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Season(db.Model):
    __tablename__ = 'Season'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    showID = db.Column(db.Integer, db.ForeignKey('Show.id'))
    seasonNumber = db.Column(db.Integer)
<<<<<<< HEAD
    synopsis = db.Column(db.String(255))
    publishDate = db.Column(db.Date)
    episodeCount = db.Column(db.Integer)
=======
    synopsis = db.Column(db.Text)
    publishDate = db.Column(db.Date)
    episodeCount = db.Column(db.Integer)
    imgURL = db.Column(db.String(500))
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

    # Relationships
    show = relationship('Show', back_populates='seasons')
    episodes = relationship('Episode', back_populates='season')

<<<<<<< HEAD
=======
    @property
    def genres(self):
        genre_set = set()
        for season in self.seasons:
            for episode in season.episodes:
                genre_set.update(episode.genres)
        return list(genre_set)

    @property
    def crew(self):
        crew_set = set()
        for season in self.seasons:
            for episode in season.episodes:
                crew_set.update(episode.crew)
        return list(crew_set)

    def to_dict(self):
        return {
            'id': self.id,
            'showID': self.showID,
            'seasonNumber': self.seasonNumber,
            'synopsis': self.synopsis,
            'publishDate': self.publishDate.isoformat() if self.publishDate else None,
            'episodeCount': self.episodeCount,
            'imgURL': self.imgURL,
            'genres': [g.name for g in self.genres],
            'crew': [c for c in self.crew],
            'episodes': [ep.id for ep in self.episodes],  # sau [ep.to_dict() for ep in self.episodes] pentru detalii
        }

>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c

class Episode(db.Model):
    __tablename__ = 'Episode'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255))
<<<<<<< HEAD
    typeID = db.Column(db.Integer, db.ForeignKey('Type.id'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.String(255))
    publishDate = db.Column(db.Date)
    seasonID = db.Column(db.Integer, db.ForeignKey('Season.id'))

    # Relationships
    media_type = relationship('Type', back_populates='episodes')
    season = relationship('Season', back_populates='episodes')
=======
    typeID = db.Column(db.Integer, db.ForeignKey('Type.typeID'))
    ageRating = db.Column(db.String(255))
    synopsis = db.Column(db.Text)
    publishDate = db.Column(db.Date)
    seasonID = db.Column(db.Integer, db.ForeignKey('Season.id'))
    imgURL = db.Column(db.String(500))
    duration = db.Column(db.Integer)
    # Relationships
    media_type = relationship('Type', back_populates='episodes')
    season = relationship('Season', back_populates='episodes')

    @property
    def genres(self):
        return list({
            genre
            for title in self.media_type.titles
            for genre in title.genres
        })

    @property
    def crew(self):
        crew_set = set()
        for title in self.media_type.titles:
            crew_set.update(title.crew)
        return [{
            'job': member.job.title,
            'worker': member.job.worker.name
        } for member in crew_set]

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'typeID': self.typeID,
            'ageRating': self.ageRating,
            'synopsis': self.synopsis,
            'publishDate': self.publishDate.isoformat() if self.publishDate else None,
            'seasonID': self.seasonID,
            'imgURL': self.imgURL,
            'genres': [g.name for g in self.genres],
            'crew': self.crew,
        }



>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
