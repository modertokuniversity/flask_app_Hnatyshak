from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Regexp


class ContactForm(FlaskForm):
    name = StringField(
        "Name",
        validators=[
            DataRequired(message="Ім'я є обов'язковим"),
            Length(min=4, max=10, message="Довжина імені від 4 до 10 символів"),
        ],
    )
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email є обов'язковим"),
            Email(message="Введіть коректний email"),
        ],
    )
    phone = StringField(
        "Phone",
        validators=[
            Regexp(
                r"^\+380\d{9}$",
                message="Телефон має бути у форматі +380XXXXXXXXX",
            )
        ],
    )
    subject = SelectField(
        "Subject",
        choices=[
            ("question", "Питання"),
            ("support", "Підтримка"),
            ("other", "Інше"),
        ],
        validators=[DataRequired(message="Оберіть тему")],
    )
    message = TextAreaField(
        "Message",
        validators=[
            DataRequired(message="Повідомлення є обов'язковим"),
            Length(max=500, message="Максимальна довжина повідомлення 500 символів"),
        ],
    )
    submit = SubmitField("Надіслати")


class LoginForm(FlaskForm):
    username = StringField(
        "Username / Email",
        validators=[DataRequired(message="Логін є обов'язковим")],
    )
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Пароль є обов'язковим"),
            Length(min=4, max=10, message="Довжина пароля від 4 до 10 символів"),
        ],
    )
    remember = BooleanField("Запам'ятати мене")
    submit = SubmitField("Увійти")
