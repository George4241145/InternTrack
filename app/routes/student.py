from datetime import date, timedelta
from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app import db
from app.models import Internship, Application, TrainingPeriod

student_bp = Blueprint("student", __name__)


def student_only():
    if current_user.role != "student":
        abort(403)


@student_bp.route("/internships")
@login_required
def internships():
    student_only()
    items = Internship.query.filter_by(status="Open").all()
    return render_template("internships.html", internships=items)


@student_bp.route("/apply/<int:internship_id>", methods=["POST"])
@login_required
def apply(internship_id):
    student_only()
    internship = db.session.get(Internship, internship_id)
    if not internship or internship.status != "Open":
        flash("This internship is not available.", "danger")
        return redirect(url_for("student.internships"))

    if Application.query.filter_by(
        student_id=current_user.id,
        internship_id=internship_id
    ).first():
        flash("You have already applied to this internship.", "warning")
        return redirect(url_for("student.internships"))

    # Students may apply to multiple different opportunities.
    # The one-active-training rule is enforced when the coordinator accepts an application.
    db.session.add(Application(student_id=current_user.id, internship_id=internship_id))
    db.session.commit()
    flash("Application submitted.", "success")
    return redirect(url_for("main.dashboard"))


@student_bp.route("/training/<int:training_id>/start", methods=["POST"])
@login_required
def start_training(training_id):
    student_only()
    training = db.session.get(TrainingPeriod, training_id)
    if not training or training.application.student_id != current_user.id:
        abort(404)
    if training.status != "NotStarted":
        flash("This training period has already been started or completed.", "warning")
        return redirect(url_for("main.dashboard"))

    start = date.today()
    training.start_date = start
    training.end_date = start + timedelta(days=training.application.internship.duration_days)
    training.status = "Active"
    db.session.commit()
    flash("Training period started successfully.", "success")
    return redirect(url_for("main.dashboard"))


@student_bp.route("/applications")
@login_required
def applications():
    student_only()
    items = Application.query.filter_by(student_id=current_user.id).all()
    return render_template("applications.html", applications=items)
