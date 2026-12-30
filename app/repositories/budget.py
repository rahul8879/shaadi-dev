"""Data access for budget."""
from app.repositories.base import Repository

repository = Repository('budget', ('item', 'category', 'planned', 'actual'))
