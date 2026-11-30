
from flask import Flask, render_template

application = Flask(__name__)


# Home Page
@application.route("/")
def index():
    return render_template("index.html")


# 404 Error Handler
@application.errorhandler(404)
def not_found(e):
    return """
    <h1>404 - Page Not Found</h1>
    <p>The page you are looking for does not exist.</p>
    <a href="/">Go Back Home</a>
    """, 404


if __name__ == "__main__":
    application.run(debug=True)
