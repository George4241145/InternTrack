from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from app.models import Internship, Application, TrainingPeriod

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return redirect("/site/index.html")

@main_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "student":
        applications = Application.query.filter_by(student_id=current_user.id).order_by(Application.applied_at.desc()).all()
        return render_template("dashboard.html", applications=applications)
    if current_user.role == "company_supervisor":
        return redirect(url_for("company.dashboard"))
    if current_user.role in ("coordinator", "university_supervisor"):
        return redirect(url_for("coordinator.dashboard"))
    return render_template("dashboard.html", applications=[])
