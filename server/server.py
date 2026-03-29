from flask import Flask, request
import json

app = Flask("myapp")

def open_json() -> dict:
    with open("server/builds.json", 'r') as file:
        data = json.load(file);
        file.close()

        return data

def save_json(data):
    with open("./builds.json", 'w') as file:
        # indent=4 делает файл красивым (с отступами), а не в одну строку
        json.dump(data, file, indent=4)

@app.route("/log", methods=["POST"])
def login():
    userame = request.form.get('username')
    password = request.form.get('password')
    
    data = open_json();

    for key in data.keys():
        if key == userame:
            if data[key]["password"] == password:
                return str(data[key]["configs"])

    return "don't correct"

@app.route("/reg", methods=["POST"])
def reg():
    userame = request.form.get('username')
    password = request.form.get('password')

    data = open_json();

    for key in data.keys():
        if key == userame:
                return "User with this name exists"

    data[userame] = {
            "password": password,
            "configs": {

                }
            }
    with open("server/builds.json", 'w') as file:
        # indent=4 делает файл красивым (с отступами), а не в одну строку
        json.dump(data, file, indent=4)

    return "Your account created"



if __name__ == "__main__":
    app.run(debug=True, port=5000)

