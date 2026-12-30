"""Data access for guests."""
from app.repositories.base import Repository

repository = Repository('guests', ('name', 'email', 'phone', 'side', 'meal'))
