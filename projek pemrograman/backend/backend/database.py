import sqlite3


def koneksi():

    return sqlite3.connect(
        "nilam.db"
    )


def buat_database():

    db=koneksi()

    cursor=db.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trees(

    id_tree INTEGER PRIMARY KEY,
    lat REAL,
    lon REAL

    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensor_readings(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_tree INTEGER,
    sensor_type INTEGER,
    value REAL,
    waktu TEXT

    )
    """)


    db.commit()

    db.close()