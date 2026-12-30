"""Data access for rsvps."""
from app.repositories.base import Repository

repository = Repository('rsvps', ('guest_id', 'status', 'note'))
