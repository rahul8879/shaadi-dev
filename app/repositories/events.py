"""Data access for events."""
from app.repositories.base import Repository

repository = Repository('events', ('title', 'event_date', 'event_time', 'venue', 'status'))
