from datetime import date

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from sqlalchemy.exc import IntegrityError

from app import db
from app.models import TrainingPeriod, Application, AttendanceRecord, Evaluation

company_bp = Blueprint("company", __name__)


def company_only():
    if current_user.role != "company_supervisor":
        abort(403)


def get_company_training(training_id):
    training = db.session.get(TrainingPeriod, training_id)
    if (
        not training
        or not training.application
        or training.application.internship.company_id != current_user.company_id
    ):
        abort(404)
    return training


@company_bp.route("/dashboard")
@login_required
def dashboard():
    company_only()
    trainings = (
        TrainingPeriod.query.join(Application)
        .join(Application.internship)
        .filter(Application.internship.has(company_id=current_user.company_id))
        .order_by(TrainingPeriod.id.desc())
        .all()
    )
    return render_template("company_dashboard.html", trainings=trainings, today=date.today())


@company_bp.route("/attendance/<int:training_id>", methods=["POST"])
@login_required
def attendance(training_id):
    company_only()
    training = get_company_training(training_id)

    if training.status != "Active":
        flash("Attendance can only be recorded during an active training period.", "warning")
        return redirect(url_for("company.dashboard"))

    status = request.form.get("status")
    if status not in ("Present", "Absent"):
        abort(400)

    existing = AttendanceRecord.query.filter_by(
        training_id=training_id,
        date=date.today()
    ).first()
    if existing:
        flash("Today's attendance has already been recorded. Duplicate records are not allowed.", "warning")
        return redirect(url_for("company.dashboard"))

    db.session.add(AttendanceRecord(
        training_id=training_id,
        date=date.today(),
        status=status,
        notes=request.form.get("notes", "").strip(),
        recorded_by=current_user.id
    ))
    try:
        db.session.commit()
        flash("Today's attendance saved.", "success")
    except IntegrityError:
        db.session.rollback()
        flash("Attendance for today already exists.", "warning")

    return redirect(url_for("company.dashboard"))


@company_bp.route("/evaluation/<int:training_id>", methods=["POST"])
@login_required
def evaluation(training_id):
    company_only()
    training = get_company_training(training_id)

    # The scenario allows final evaluation only after the training end date.
    if date.today() <= training.end_date:
        flash("The final evaluation can only be submitted after the training end date.", "warning")
        return redirect(url_for("company.dashboard"))

    if training.status != "Active":
        flash("Only an active training period can be evaluated.", "warning")
        return redirect(url_for("company.dashboard"))

    try:
        score = int(request.form.get("score", ""))
        if not 0 <= score <= 100:
            raise ValueError
    except (TypeError, ValueError):
        flash("Score must be from 0 to 100.", "danger")
        return redirect(url_for("company.dashboard"))

    comments = request.form.get("comments", "").strip()
    evaluation_record = training.evaluation

    if evaluation_record is None:
        evaluation_record = Evaluation(
            training_id=training.id,
            score=score,
            comments=comments,
            status="Submitted",
            entered_by=current_user.id
        )
        db.session.add(evaluation_record)
    elif evaluation_record.status == "NeedsRevision":
        # Update the existing evaluation; do not create another record.
        evaluation_record.score = score
        evaluation_record.comments = comments
        evaluation_record.status = "Submitted"
        evaluation_record.entered_by = current_user.id
    else:
        flash("This evaluation is already submitted and is waiting for university review.", "warning")
        return redirect(url_for("company.dashboard"))

    db.session.commit()
    flash("Final evaluation submitted for university review.", "success")
    return redirect(url_for("company.dashboard"))
