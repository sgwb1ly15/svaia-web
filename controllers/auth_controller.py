from flask import Blueprint, request, render_template, redirect, url_for, session
from services.auth_client_service import login_api

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login_post():
    if "token" in session:
        return redirect(url_for("app.panel"))

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        data, err = login_api(username, password)
        if data:
            session["token"] = data["access_token"]
            session["user"] = data["user"]
            return redirect(url_for("app.panel"))
        return render_template("login.html", error=err)
        
    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("app.index"))
