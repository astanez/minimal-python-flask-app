from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return '<h1 style="font-size: 50px;">Hello from python flask app! 🚀</h1>'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)