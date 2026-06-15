from database import koneksi
from sensor import simpan_sensor



def tambah_tanaman(
id_tree,
lat,
lon
):


    db=koneksi()

    cur=db.cursor()



    cur.execute(
    """
    INSERT INTO trees
    VALUES(?,?,?)
    """,
    (
    id_tree,
    lat,
    lon
    )
    )


    db.commit()

    db.close()



    # otomatis baca semua sensor
    simpan_sensor(id_tree)





def hapus_tanaman(id_tree):


    db=koneksi()

    cur=db.cursor()



    cur.execute(
    "DELETE FROM trees WHERE id_tree=?",
    (id_tree,)
    )


    cur.execute(
    "DELETE FROM sensor_readings WHERE id_tree=?",
    (id_tree,)
    )


    db.commit()

    db.close()






def daftar_tanaman():

    db=koneksi()

    data=db.execute(
    "SELECT * FROM trees"
    ).fetchall()


    db.close()

    return data