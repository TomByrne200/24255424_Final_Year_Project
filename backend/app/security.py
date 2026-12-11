"""Password hashing and session tokens.

BASELINE IMPLEMENTATION: this is the starting point that the project will
assess and then harden. Known limitations to evaluate later include:
  - tokens are kept in memory, never expire and are lost on restart
  - no account lockout or rate limiting on login
  - no multi-factor authentication
Record each finding in the Traceability tab before changing anything.
"""
import hashlib
import hmac
import secrets

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User

_ITERATIONS = 100_000
_tokens: dict[str, int] = {}  # token -> user id
_bearer = HTTPBearer(auto_error=False)


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), _ITERATIONS)
    return f"{salt}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        salt, expected = stored.split("$", 1)
    except ValueError:
        return False
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), _ITERATIONS)
    return hmac.compare_digest(digest.hex(), expected)


def create_token(user: User) -> str:
    token = secrets.token_urlsafe(32)
    _tokens[token] = user.id
    return token


def revoke_token(token: str) -> None:
    _tokens.pop(token, None)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
) -> User:
    """FastAPI dependency: the logged-in user, or 401."""
    if credentials is None or credentials.credentials not in _tokens:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    user = db.get(User, _tokens[credentials.credentials])
    if user is None or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    return user
