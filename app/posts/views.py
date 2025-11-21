from datetime import datetime

from flask import (
    render_template,
    redirect,
    url_for,
    flash,
    request,
    session,
)

from app import db
from app.posts import posts_bp
from app.posts.models import Post
from app.posts.forms import PostForm


@posts_bp.route("/create", methods=["GET", "POST"])
def create_post():
    form = PostForm()

    if form.validate_on_submit():
        author = session.get("user") or "Anonymous"
        publish_date = form.publish_date.data or datetime.utcnow()

        post = Post(
            title=form.title.data,
            content=form.content.data,
            is_active=form.enabled.data,
            posted=publish_date,
            category=form.category.data,
            author=author,
        )
        db.session.add(post)
        db.session.commit()
        flash("Post added successfully", "success")
        return redirect(url_for("posts.list_posts"))

    if request.method == "POST":
        flash("Будь ласка, виправте помилки у формі", "danger")

    return render_template("posts/add_post.html", title="Add post", form=form)


@posts_bp.route("/", methods=["GET"])
def list_posts():
    stmt = db.select(Post).where(Post.is_active.is_(True)).order_by(Post.posted.desc())
    posts = db.session.scalars(stmt).all()
    return render_template("posts/posts.html", title="All posts", posts=posts)


@posts_bp.route("/<int:post_id>", methods=["GET"])
def detail_post(post_id: int):
    post = db.get_or_404(Post, post_id)
    return render_template("posts/detail_post.html", title=post.title, post=post)


@posts_bp.route("/<int:post_id>/update", methods=["GET", "POST"])
def update_post(post_id: int):
    post = db.get_or_404(Post, post_id)
    form = PostForm(obj=post)

    # синхронізація поля дати між моделлю та формою
    if request.method == "GET":
        form.publish_date.data = post.posted

    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        post.is_active = form.enabled.data
        post.category = form.category.data
        post.posted = form.publish_date.data or post.posted
        post.author = session.get("user") or post.author or "Anonymous"

        db.session.commit()
        flash("Post updated successfully", "success")
        return redirect(url_for("posts.detail_post", post_id=post.id))

    if request.method == "POST":
        flash("Будь ласка, виправте помилки у формі", "danger")

    return render_template("posts/add_post.html", title="Edit post", form=form, post=post)


@posts_bp.route("/<int:post_id>/delete", methods=["GET", "POST"])
def delete_post(post_id: int):
    post = db.get_or_404(Post, post_id)

    if request.method == "POST":
        db.session.delete(post)
        db.session.commit()
        flash("Post deleted successfully", "success")
        return redirect(url_for("posts.list_posts"))

    return render_template("posts/delete_confirm.html", title="Delete post", post=post)
