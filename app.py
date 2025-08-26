'''
from flask import Flask, Response

app = Flask(__name__)

@app.route("/")
def welcome():
    return "hello how are u"

@app.route("/index")
def index():
    return "welcome to this flask index hello how next time sure"

if __name__ == "__main__":
    app.run(debug = True)
    '''