from flask import Blueprint, render_template

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/about")
def about():
    return render_template("about.html")

@main.route("/contact_bp")
def contact():
    return render_template("contact.html")


@main.route("/blog")
def blog():
    return render_template("blog.html")

@main.route("/cart")
def cart():
    return render_template("cart.html")