from data_ingestion import get_data
from data.cretendials import credentials

def load_data(size: int, sqlengine: str = None, user: str = credentials["user"], password: str = credentials["password"]) -> pd.DataFrame:
    if sqlengine is None:
        #make sure to have the sqlite3 library installed and enough permissions and space to create the database
        import sqlite3
        with sqlite3.connect("complaints.db") as conn:
            data = get_data(size)
            data.to_sql("complaints", conn, if_exists="append", index=False)
    elif sqlengine == "postgresql":
        import psycopg2
        conn = psycopg2.connect(
            host="localhost",
            database="complaints",
            user=user,
            password=password
        )
        data = get_data(size)
        data.to_sql("complaints", conn, if_exists="append", index=False)
    return data