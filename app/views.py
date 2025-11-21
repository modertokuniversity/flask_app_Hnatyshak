import os
from datetime import datetime

from flask import render_template, request, redirect, url_for, flash, session

from app import app
from app.forms import ContactForm


@app.route("/")
@app.route("/resume")
def resume():
    return render_template("resume.html", title="Резюме")


@app.route("/contacts", methods=["GET", "POST"])
@app.route("/contact", methods=["GET", "POST"])
def contacts():
    form = ContactForm()
    last_data = session.get("contact_last")

    if form.validate_on_submit():
        data = {
            "name": form.name.data,
            "email": form.email.data,
            "phone": form.phone.data,
            "subject": form.subject.data,
            "message": form.message.data,
            "timestamp": datetime.utcnow().isoformat(),
        }

        log_line = (
            f"[{data['timestamp']}] "
            f"name={data['name']}, email={data['email']}, "
            f"phone={data['phone']}, subject={data['subject']}, "
            f"message={data['message'].replace(os.linesep, ' ')}\n"
        )
        try:
            log_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "contact.log")
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(log_line)
            flash(f"Повідомлення успішно надіслано, {data['name']} ({data['email']})", "success")
            session["contact_last"] = data
        except Exception:
            flash(
                f"Сталася помилка під час запису даних, {data['name']} ({data['email']})",
                "danger",
            )

        return redirect(url_for("contacts"))

    if request.method == "POST":
        flash("Будь ласка, виправте помилки у формі", "danger")

    return render_template("contacts.html", title="Контакти", form=form, last_data=last_data)
