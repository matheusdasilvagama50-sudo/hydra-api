from flask import Flask, request, jsonify

app = Flask(__name__)

configs = {}

@app.route("/salvar", methods=["POST"])
def salvar():
    data = request.json
    guild_id = str(data.get("guild_id"))

    configs[guild_id] = data

    return jsonify({"status": "salvo"})

@app.route("/config/<guild_id>")
def config(guild_id):
    return jsonify(configs.get(str(guild_id), {}))

@app.route("/")
def home():
    return "Hydra API Online 🚀"

app.run(host="0.0.0.0", port=10000)
