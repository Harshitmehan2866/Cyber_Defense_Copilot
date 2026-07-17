import sqlite3


def init_db():

    conn = sqlite3.connect(
        "database/memory.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS investigations (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            module TEXT,

            input_data TEXT,

            result TEXT
        )
        """
    )

    conn.commit()

    conn.close()


def save_investigation(
    module,
    input_data,
    result
):

    conn = sqlite3.connect(
        "database/memory.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO investigations (
            module,
            input_data,
            result
        )

        VALUES (?, ?, ?)
        """,
        (
            module,
            input_data,
            result
        )
    )

    conn.commit()

    conn.close()


def load_investigations():

    conn = sqlite3.connect(
        "database/memory.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM investigations
        ORDER BY id DESC
        """
    )

    rows = cursor.fetchall()

    conn.close()

    return rows