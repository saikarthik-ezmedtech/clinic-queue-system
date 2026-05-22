"""Database layer.

This package owns SQLAlchemy engine/session setup and shared ORM base classes.
Repositories receive sessions from here instead of creating connections
directly, which keeps transaction boundaries explicit.
"""

