from datetime import datetime

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length
from wtforms.fields import DateTimeLocalField


class PostForm(FlaskForm):
    title = StringField(
        "Title",
        validators=[
            DataRequired(message="Заголовок обов'язковий"),
            Length(min=3, max=150, message="Від 3 до 150 символів"),
        ],
    )
    content = TextAreaField(
        "Content",
        validators=[DataRequired(message="Контент обов'язковий")],
    )
    enabled = BooleanField("Is active", default=True)
    publish_date = DateTimeLocalField(
        "Publish date",
        default=datetime.utcnow,
        format="%Y-%m-%dT%H:%M",
    )
    category = SelectField(
        "Category",
        choices=[
            ("news", "News"),
            ("publication", "Publication"),
            ("tech", "Tech"),
            ("other", "Other"),
        ],
        default="other",
        validators=[DataRequired(message="Оберіть категорію")],
    )
    submit = SubmitField("Save")
