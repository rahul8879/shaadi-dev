"""Data access for vendors."""
from app.repositories.base import Repository

repository = Repository('vendors', ('name', 'category', 'quote', 'contact', 'status'))
