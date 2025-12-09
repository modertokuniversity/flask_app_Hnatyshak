from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange

class RecipeForm(FlaskForm):
    title = StringField("Назва страви", validators=[DataRequired(), Length(max=150)])
    description = TextAreaField("Опис приготування", validators=[DataRequired()])
    cooking_time = IntegerField(
        "Час приготування (хвилин)",
        validators=[DataRequired(), NumberRange(min=1, max=600)]
    )
    category_id = SelectField("Категорія", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Зберегти")
