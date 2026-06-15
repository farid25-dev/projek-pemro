from flask import Flask,jsonify,request
from flask_cors import CORS


from database import buat_database
from tanaman import *


app=Flask(__name__)

CORS(app)


buat_database()



@app.route("/")
def home():

    return "IoT Nilam Server Aktif"




@app.route("/tanaman",methods=["GET"])
def get_tanaman():


    return jsonify(
    daftar_tanaman()
    )




@app.route("/tanaman",methods=["POST"])
def add():


    data=request.json


    tambah_tanaman(
        data["id_tree"],
        data["lat"],
        data["lon"]
    )


    return jsonify(
    {
    "status":"berhasil"
    }
    )





@app.route(
"/sensor/tarik",
methods=["POST"]
)
def tarik():


    id_tree=request.json["id_tree"]


    simpan_sensor(id_tree)


    return jsonify(
    {
    "status":"data sensor masuk"
    }
    )





@app.route("/hapus/<int:id>")
def hapus(id):

    hapus_tanaman(id)

    return jsonify(
    {
    "hapus":id
    }
    )




app.run(
host="0.0.0.0",
port=5000
)