from flask import Flask

METHODS = ["GET", "HEAD", "POST", "PUT", "DELETE", "CONNECT", "OPTIONS", "TRACE", "PATCH"]

app = Flask(__name__, static_folder=None)


@app.route("/", methods=METHODS)
@app.route("/<path:path>", methods=METHODS)
def hello(path=None):
    return "Hello, World!\n", 200


print("Server running at[ http://127.0.0.1:3000/](http://127.0.0.1:3000/)")

app.run(host="0.0.0.0", port=3000)
