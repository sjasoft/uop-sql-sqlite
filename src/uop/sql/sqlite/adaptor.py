import sqlite3
from uop.sql.base import adaptor as base
from uop.sql.sqlite import table
from uop.sql.sqlite.table import Table
import sqlite3


class SQLDatabase(base.SQLBaseDatabase):
    """MariaDB adaptor."""

    def row_as_dict(self, row):
        return dict(row)

    def set_autocommit(self, connection, autocommit=True):
        connection.isolation_level = None if autocommit else ""

    def open_db(self):
        """Opens the database connection."""

        self._conn = self._autoconn = sqlite3.connect(self._db_name)
        self._conn.row_factory = sqlite3.Row
        super().open_db()

    def get_existing_tables(self):
        cursor = self.get_cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        res = [row[0] for row in cursor.fetchall()]
        cursor.close()
        return res


class SQLCollection(base.SQLBaseCollection):
    Table_Class = Table
