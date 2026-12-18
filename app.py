from flask import Flask
from werkzeug.routing import BaseConverter

app = Flask(__name__, static_folder=None)


class AnyPathConverter(BaseConverter):
    regex = ".*"
    part_isolating = False


app.url_map.converters["anypath"] = AnyPathConverter

METHODS = ["GET", "HEAD", "POST", "PUT", "DELETE", "CONNECT", "OPTIONS", "TRACE", "PATCH"]


@app.route("/<anypath:path>", methods=METHODS)
def hello(path):
    return "Hello, World!\n"


print("Server running at http://127.0.0.1:3000/")

app.run(port=3000)
