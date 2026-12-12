
import os
import psycopg2


def get_db_connection():
    try:
        password = os.environ.get("DB_PASSWORD")

        if not password:
            raise RuntimeError(
                "DB_PASSWORD environment variable is not set."
            )

        connection = psycopg2.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            database=os.environ.get("DB_NAME", "florasens_db"),
            user=os.environ.get("DB_USER", "postgres"),
            password=password,
            port=os.environ.get("DB_PORT", "5432"),
            connect_timeout=5,
            options="-c lc_messages=C"
        )

        return connection

    except psycopg2.Error as error:
        print("Database connection error:", repr(error))
        raise
