from flask import render_template, session
from app.main import main_bp


@main_bp.route("/")
@main_bp.route("/resume")
def resume():
    return render_template("resume.html", title="Резюме")


@main_bp.route("/contacts")
@main_bp.route("/contact")
def contacts():
    last_data = session.get("contact_last")
    return render_template("contacts.html", title="Контакти", last_data=last_data, form=None)
