"""Data access for seating."""
from app.repositories.base import Repository

repository = Repository('seating', ('guest_id', 'table_number'))
