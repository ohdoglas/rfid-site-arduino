from flask import Flask, jsonify, send_from_directory
import serial
import json
import threading

app = Flask(__name__, static_folder="static")

arduino = serial.Serial("COM7", 9600, timeout=1)

ultimo_uid = None

def leitor_serial():
    global ultimo_uid
    while True:
        try:
            linha = arduino.readline().decode().strip()
            if linha:
                partes = linha.split(" ")
                uid = " ".join([p.zfill(2).upper() for p in partes])
                print("UID recebido:", uid)
                ultimo_uid = uid
        except:
            pass

threading.Thread(target=leitor_serial, daemon=True).start()

def carregar_alunos():
    with open("alunos.json") as f:
        return json.load(f)["alunos"]

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/login")
def login():
    global ultimo_uid

    if not ultimo_uid:
        return jsonify({"status": "aguardando"})

    alunos = carregar_alunos()

    for aluno in alunos:
        if aluno["uid"].upper() == ultimo_uid:
            return jsonify({"status": "ok", "nome": aluno["nome"]})

    return jsonify({"status": "negado", "uid": ultimo_uid})

app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)
