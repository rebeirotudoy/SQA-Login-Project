
from flask import Flask, render_template, request

app = Flask(__name__)

VALID_USERNAME = "admin"
VALID_PASSWORD = "12345"


@app.route("/", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == "" or password == "":
            error = "All fields are required."

        elif username == VALID_USERNAME and password == VALID_PASSWORD:
            return render_template(
                "dashboard.html",
                username=username
            )

        else:
            error = "Invalid username or password."

    return render_template("login.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)
