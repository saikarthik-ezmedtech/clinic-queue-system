from passlib.context import CryptContext

# Password hashing is centralized here so all auth code uses the same algorithm.
password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash a plain-text password before storing it in the database."""
    return password_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Check whether a plain password matches a stored bcrypt hash."""
    return password_context.verify(plain_password, hashed_password)

