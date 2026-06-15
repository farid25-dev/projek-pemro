import requests
from datetime import datetime



NPM="2404105010040"



def baca_sensor(id_tree):

    hasil=[]


    for sensor in range(10):


        url=f"""
https://belajar-python-unsyiah.an.r.appspot.com/sensor/read?
npm={NPM}&id_tree={id_tree}&sensor_type={sensor}
"""


        r=requests.get(
            url.replace("\n","")
        )


        data=r.json()


        hasil.append(data)



    return hasil



def simpan_sensor(id_tree):


    from database import koneksi


    data=baca_sensor(id_tree)


    db=koneksi()

    cur=db.cursor()


    for d in data:


        cur.execute(
        """
        INSERT INTO sensor_readings
        (id_tree,sensor_type,value,waktu)
        VALUES(?,?,?,?)
        """,
        (
        id_tree,
        d["sensor_type"],
        d["value"],
        d["when"]
        )
        )


    db.commit()

    db.close()