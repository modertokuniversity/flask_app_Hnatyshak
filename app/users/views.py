from flask import (
    render_template,
    redirect,
    url_for,
    request,
    session,
    flash,
    make_response,
)

from app.users import users_bp
from app.forms import LoginForm


@users_bp.route("/hi/<name>")
def greetings(name):
    age = request.args.get("age")
    return render_template("users/hi.html", name=name, age=age)


@users_bp.route("/admin")
def admin():
    return redirect(url_for("users.greetings", name="ADMINISTRATOR", age=45))


VALID_USERNAME = "denys"
VALID_PASSWORD = "12345"


@users_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    last_login = session.get("login_last")

    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            session["user"] = username
            session["remember"] = bool(form.remember.data)
            session["login_last"] = {
                "username": username,
                "remember": bool(form.remember.data),
            }

            remember_text = "з опцією 'remember'" if form.remember.data else "без опції 'remember'"
            flash(f"Вхід успішний для {username} ({remember_text})", "success")
            return redirect(url_for("users.profile"))
        else:
            flash("Невірні дані автентифікації", "danger")
            return redirect(url_for("users.login"))

    if request.method == "POST":
        flash("Будь ласка, виправте помилки у формі входу", "danger")

    return render_template("users/login.html", title="Вхід", form=form, last_login=last_login)


@users_bp.route("/profile", methods=["GET", "POST"])
def profile():
    username = session.get("user")
    if not username:
        flash("Спочатку увійдіть у систему", "warning")
        return redirect(url_for("users.login"))

    theme = request.cookies.get("theme", "light")
    response = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add_cookie":
            key = request.form.get("cookie_key")
            value = request.form.get("cookie_value")
            max_age = request.form.get("cookie_max_age")

            if not key or not value:
                flash("Ключ і значення кукі обов'язкові", "danger")
            else:
                try:
                    max_age_int = int(max_age) if max_age else 3600
                except ValueError:
                    max_age_int = 3600

                response = make_response(redirect(url_for("users.profile")))
                response.set_cookie(key, value, max_age=max_age_int)
                flash(f"Кукі '{key}' успішно додано", "success")

        elif action == "delete_cookie":
            key = request.form.get("cookie_key_delete")
            if key:
                response = make_response(redirect(url_for("users.profile")))
                response.delete_cookie(key)
                flash(f"Кукі '{key}' видалено", "info")
            else:
                flash("Вкажіть ключ кукі для видалення", "danger")

        elif action == "delete_all_cookies":
            response = make_response(redirect(url_for("users.profile")))
            for k in request.cookies.keys():
                if k != "session":
                    response.delete_cookie(k)
            flash("Усі кукі (крім session) видалено", "info")

    if response:
        return response

    cookies = request.cookies.items()
    return render_template(
        "users/profile.html",
        title="Профіль",
        username=username,
        theme=theme,
        cookies=cookies,
    )


@users_bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Ви вийшли з системи", "success")
    return redirect(url_for("users.login"))


@users_bp.route("/set_theme/<string:theme>")
def set_theme(theme: str):
    if theme not in ("light", "dark"):
        theme = "light"

    response = make_response(redirect(url_for("users.profile")))
    response.set_cookie("theme", theme, max_age=60 * 60 * 24 * 30)
    flash(f"Тема '{theme}' застосована", "success")
    return response
