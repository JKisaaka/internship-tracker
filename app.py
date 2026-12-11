from datetime import date

from flask import Flask, redirect, render_template, request, url_for

from application import Application
from database import (
    add_application,
    create_table,
    delete_application,
    get_applications,
    update_status,
)

STATUSES = ["Applied", "Interview", "Offer", "Rejected"]

app = Flask(__name__)
create_table()


@app.route("/")
def home():
    return render_template(
        "index.html", applications=get_applications(), statuses=STATUSES
    )


@app.route("/add", methods=["POST"])
def add():
    company = request.form["company"].strip()
    role = request.form["role"].strip()
    if company and role:
        add_application(Application(company, role, str(date.today())))
    return redirect(url_for("home"))


@app.route("/update/<int:app_id>", methods=["POST"])
def update(app_id):
    status = request.form["status"]
    if status in STATUSES:
        update_status(app_id, status)
    return redirect(url_for("home"))


@app.route("/delete/<int:app_id>", methods=["POST"])
def delete(app_id):
    delete_application(app_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
    