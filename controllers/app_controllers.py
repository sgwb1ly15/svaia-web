from flask import Blueprint, render_template, session, redirect, url_for
from services.data_client_service import get_recursos

app_bp = Blueprint("app", __name__)

@app_bp.route("/")
def index():
    return render_template("index.html")

@app_bp.route("/chat")
def chat():
    if "token" not in session:
        return redirect(url_for("auth.login_post"))
    return render_template("chat.html", jwt_token=session["token"])

@app_bp.route("/panel")
def panel():
    if "token" not in session:
        return redirect(url_for("auth.login_post"))
    
    recursos = get_recursos(session["token"])
    return render_template("panel.html", recursos=recursos, jwt_token=session["token"], current_user=session["user"])
