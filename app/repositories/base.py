"""Shared CRUD helpers. Table/column names are developer-controlled constants."""
from app.db.connection import connect
from app.errors import DomainError
import sqlite3

class Repository:
    def __init__(self, table: str, columns: tuple[str, ...]):
        self.table, self.columns = table, columns

    def list(self):
        with connect() as db:
            return [dict(row) for row in db.execute(f"SELECT * FROM {self.table} ORDER BY id")]

    def get(self, record_id: int):
        with connect() as db:
            row = db.execute(f"SELECT * FROM {self.table} WHERE id=?", (record_id,)).fetchone()
            if row is None:
                raise DomainError("Record not found", 404)
            return dict(row)

    def create(self, payload: dict):
        cols = ", ".join(self.columns)
        marks = ", ".join("?" for _ in self.columns)
        try:
            with connect() as db:
                cursor = db.execute(f"INSERT INTO {self.table} ({cols}) VALUES ({marks})",
                                    tuple(payload[c] for c in self.columns))
                return dict(db.execute(f"SELECT * FROM {self.table} WHERE id=?", (cursor.lastrowid,)).fetchone())
        except sqlite3.IntegrityError as exc:
            raise DomainError("Record violates a data constraint", 409) from exc

    def update(self, record_id: int, payload: dict):
        assignments = ", ".join(f"{c}=?" for c in self.columns)
        try:
            with connect() as db:
                cursor = db.execute(f"UPDATE {self.table} SET {assignments} WHERE id=?",
                    (*[payload[c] for c in self.columns], record_id))
                if not cursor.rowcount:
                    raise DomainError("Record not found", 404)
                return dict(db.execute(f"SELECT * FROM {self.table} WHERE id=?", (record_id,)).fetchone())
        except sqlite3.IntegrityError as exc:
            raise DomainError("Record violates a data constraint", 409) from exc

    def delete(self, record_id: int):
        with connect() as db:
            cursor = db.execute(f"DELETE FROM {self.table} WHERE id=?", (record_id,))
            if not cursor.rowcount:
                raise DomainError("Record not found", 404)
