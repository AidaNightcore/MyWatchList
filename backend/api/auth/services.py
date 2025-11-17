import secrets
<<<<<<< HEAD
from datetime import datetime, timedelta
from api.common.database import db
from .models import User, RefreshToken
import re
=======
from datetime import datetime, timedelta, timezone
from api.common.database import db
from .models import User, RefreshToken
import re
from api.common.email_service import (
    send_account_creation_email,
)
from ..watchlist.models import Watchlist
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c


class AuthService:
    @staticmethod
    def validate_registration(data):
        errors = {}

        if not data.get('name'):
            errors['name'] = "Name is required"

        if not data.get('email'):
            errors['email'] = "Email is required"
        elif not re.match(r'^[^@]+@[^@]+\.[^@]+$', data['email']):
            errors['email'] = "Invalid email format"
        elif User.query.filter_by(email=data['email']).first():
            errors['email'] = "Email already registered"

        if not data.get('username'):
            errors['username'] = "Username is required"
        elif len(data['username']) < 3:
            errors['username'] = "Username must be at least 3 characters"
        elif not data['username'].isalnum():
            errors['username'] = "Username must be alphanumeric"
        elif User.query.filter_by(username=data['username']).first():
            errors['username'] = "Username already taken"

        if not data.get('password'):
            errors['password'] = "Password is required"
        elif len(data['password']) < 8:
            errors['password'] = "Password must be at least 8 characters"

        return errors

    @staticmethod
    def create_user(data):
        new_user = User(
            name=data['name'],
            email=data['email'],
            username=data['username'],
            birthday=data.get('birthday')
        )
        new_user.set_password(data['password'])
        db.session.add(new_user)
<<<<<<< HEAD
        db.session.commit()
=======
        db.session.flush()
        new_user.createdAt=datetime.now(timezone.utc)
        watchlist = Watchlist(userID=new_user.id)
        db.session.commit()
        send_account_creation_email(new_user)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
        return new_user

    @staticmethod
    def validate_login(data):
        errors = {}

        if not data.get('password'):
            errors['password'] = "Password is required"

        if not data.get('email') and not data.get('username'):
            errors['credentials'] = "Email or username is required"

        return errors

    @staticmethod
    def authenticate(data):
        if data.get('email'):
            user = User.query.filter_by(email=data['email']).first()
        elif data.get('username'):
            user = User.query.filter_by(username=data['username']).first()
        else:
            return None

        if user and user.check_password(data['password']):
<<<<<<< HEAD
            user.last_login = datetime.utcnow()
=======
            user.lastLogin = datetime.now(timezone.utc)
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
            db.session.commit()
            return user
        return None

    @staticmethod
    def create_refresh_token(user):
<<<<<<< HEAD
        RefreshToken.query.filter_by(user_id=user.id).update({"revoked": True})

        token = secrets.token_urlsafe(128)
        expires_at = datetime.utcnow() + timedelta(days=30)

        refresh_token = RefreshToken(
            user_id=user.id,
            token=token,
            expires_at=expires_at
=======
        RefreshToken.query.filter_by(userID=user.id).update({"revoked": True})

        token = secrets.token_urlsafe(128)
        expiresAt = datetime.now(timezone.utc) + timedelta(days=30)

        refresh_token = RefreshToken(
            userID=user.id,
            token=token,
            expiresAt=expiresAt
>>>>>>> 518dbed54349b4ed9d2f886c3f6b3a0da66c707c
        )
        db.session.add(refresh_token)
        db.session.commit()
        return refresh_token

    @staticmethod
    def revoke_refresh_token(jti):
        token = RefreshToken.query.filter_by(token=jti).first()
        if token:
            token.revoked = True
            db.session.commit()