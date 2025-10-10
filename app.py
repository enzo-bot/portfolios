from flask import *

app = Flask(__name__)

@app.route("/")
def accueil():
    return render_template('accueil.html')