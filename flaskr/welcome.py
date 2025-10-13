from flask import (
    Blueprint, flash, render_template
)

bp = Blueprint('welcome', __name__, url_prefix='/')

@bp.route('/', methods=['GET'])
def welcome_page():
    return render_template('welcome.html')