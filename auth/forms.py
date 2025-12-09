from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Пароль", validators=[DataRequired()])
    remember_me = BooleanField("Запам'ятати мене")
    submit = SubmitField("Увійти")


class RegisterForm(FlaskForm):
    username = StringField("Логін", validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField(
        "Пароль",
        validators=[DataRequired(), Length(min=6)]
    )
    password2 = PasswordField(
        "Повторіть пароль",
        validators=[DataRequired(), EqualTo("password", message="Паролі не співпадають")]
    )
    submit = SubmitField("Зареєструватися")
