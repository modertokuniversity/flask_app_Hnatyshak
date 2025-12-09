from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from recipes import recipes_bp
from extensions import db
from models import Recipe, Category
from recipes.forms import RecipeForm


@recipes_bp.route("/recipes")
@login_required
def list_recipes():
    search = request.args.get("q", "", type=str)
    sort = request.args.get("sort", "title")
    query = Recipe.query.filter_by(user_id=current_user.id)

    if search:
        like = f"%{search}%"
        query = query.filter(Recipe.title.ilike(like))

    if sort == "time":
        query = query.order_by(Recipe.cooking_time.asc())
    else:
        query = query.order_by(Recipe.title.asc())

    recipes = query.all()
    return render_template("recipes/list.html", recipes=recipes, search=search, sort=sort)


@recipes_bp.route("/recipes/create", methods=["GET", "POST"])
@login_required
def create_recipe():
    form = RecipeForm()
    form.category_id.choices = [(c.id, c.name) for c in Category.query.order_by(Category.name)]
    if form.validate_on_submit():
        recipe = Recipe(
            title=form.title.data,
            description=form.description.data,
            cooking_time=form.cooking_time.data,
            category_id=form.category_id.data,
            user_id=current_user.id,
        )
        db.session.add(recipe)
        db.session.commit()
        flash("Рецепт успішно створено!", "success")
        return redirect(url_for("recipes.list_recipes"))
    return render_template("recipes/form.html", form=form, title="Новий рецепт")


@recipes_bp.route("/recipes/<int:recipe_id>")
@login_required
def recipe_detail(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    if recipe.user_id != current_user.id:
        flash("Ви не маєте доступу до цього рецепту.", "danger")
        return redirect(url_for("recipes.list_recipes"))
    return render_template("recipes/detail.html", recipe=recipe)


@recipes_bp.route("/recipes/<int:recipe_id>/edit", methods=["GET", "POST"])
@login_required
def edit_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    if recipe.user_id != current_user.id:
        flash("Редагувати можна тільки власні рецепти.", "danger")
        return redirect(url_for("recipes.list_recipes"))

    form = RecipeForm(obj=recipe)
    form.category_id.choices = [(c.id, c.name) for c in Category.query.order_by(Category.name)]
    if form.validate_on_submit():
        recipe.title = form.title.data
        recipe.description = form.description.data
        recipe.cooking_time = form.cooking_time.data
        recipe.category_id = form.category_id.data
        db.session.commit()
        flash("Рецепт оновлено.", "success")
        return redirect(url_for("recipes.recipe_detail", recipe_id=recipe.id))
    return render_template("recipes/form.html", form=form, title="Редагувати рецепт")


@recipes_bp.route("/recipes/<int:recipe_id>/delete", methods=["POST"])
@login_required
def delete_recipe(recipe_id):
    recipe = Recipe.query.get_or_404(recipe_id)
    if recipe.user_id != current_user.id:
        flash("Видаляти можна тільки власні рецепти.", "danger")
        return redirect(url_for("recipes.list_recipes"))
    db.session.delete(recipe)
    db.session.commit()
    flash("Рецепт видалено.", "info")
    return redirect(url_for("recipes.list_recipes"))
