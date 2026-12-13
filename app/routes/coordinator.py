from datetime import date, timedelta
from pathlib import Path

from flask import (
    Blueprint, render_template, request, redirect,
    url_for, flash, abort, send_file, current_app
)
from flask_login import login_required, current_user

from app import db
from app.models import (
    Application, Internship, Company,
    TrainingPeriod, Evaluation, Document
)

coordinator_bp = Blueprint("coordinator", __name__)


def coordinator_or_university():
    if current_user.role not in ("coordinator", "university_supervisor"):
        abort(403)


@coordinator_bp.route("/dashboard")
@login_required
def dashboard():
    coordinator_or_university()
    applications = Application.query.order_by(Application.applied_at.desc()).all()
    internships = Internship.query.all()
    evaluations = Evaluation.query.order_by(Evaluation.id.desc()).all()
    companies = Company.query.order_by(Company.name.asc()).all()
    return render_template(
        "coordinator_dashboard.html",
        applications=applications,
        internships=internships,
        evaluations=evaluations,
        companies=companies,
        today=date.today()
    )


@coordinator_bp.route("/application/<int:application_id>/cv/<action>")
@login_required
def application_cv(application_id, action):
    coordinator_or_university()
    if action not in ("view", "download"):
        abort(404)

    application = db.session.get(Application, application_id)
    if not application:
        abort(404)

    document = Document.query.filter_by(application_id=application.id).first()
    if not document:
        abort(404, description="CV not found.")

    upload_dir = (Path(current_app.instance_path) / "cv_uploads").resolve()
    stored_path = Path(document.file_path)
    file_path = stored_path.resolve()

    # Older records may contain an absolute path from the original computer.
    # If that path changed after moving the project, recover the file by its stored filename.
    if not file_path.is_relative_to(upload_dir) or not file_path.is_file():
        file_path = (upload_dir / stored_path.name).resolve()

    if not file_path.is_relative_to(upload_dir) or not file_path.is_file():
        abort(404)

    return send_file(
        file_path,
        as_attachment=(action == "download"),
        download_name=document.file_name
    )


@coordinator_bp.route("/application/<int:application_id>/<decision>", methods=["POST"])
@login_required
def decide_application(application_id, decision):
    if current_user.role != "coordinator":
        abort(403)
    application = db.session.get(Application, application_id)
    if not application or decision not in ("accept", "reject"):
        abort(404)

    if application.status != "Pending":
        flash("This application has already been processed.", "warning")
        return redirect(url_for("coordinator.dashboard"))

    if decision == "reject":
        application.status = "Rejected"
        db.session.commit()
        flash("Application rejected.", "success")
        return redirect(url_for("coordinator.dashboard"))

    internship = application.internship
    if internship.status != "Open":
        flash("This opportunity is closed and cannot accept applications.", "danger")
        return redirect(url_for("coordinator.dashboard"))

    accepted_count = Application.query.filter_by(
        internship_id=internship.id,
        status="Accepted"
    ).count()
    if accepted_count >= internship.capacity:
        flash("This opportunity has reached its capacity.", "danger")
        return redirect(url_for("coordinator.dashboard"))

    unfinished_training = (
        TrainingPeriod.query.join(Application)
        .filter(
            Application.student_id == application.student_id,
            TrainingPeriod.status.in_(["NotStarted", "Active"])
        )
        .first()
    )
    accepted_without_training = Application.query.filter_by(
        student_id=application.student_id,
        status="Accepted"
    ).first()

    if unfinished_training or accepted_without_training:
        flash("Student already has an accepted or unfinished training period.", "danger")
        return redirect(url_for("coordinator.dashboard"))

    application.status = "Accepted"
    training = TrainingPeriod(
        application_id=application.id,
        start_date=date.today(),
        end_date=date.today() + timedelta(days=internship.duration_days),
        status="NotStarted"
    )
    db.session.add(training)
    db.session.commit()
    flash("Application accepted. One training period was created and is waiting for the student to start.", "success")
    return redirect(url_for("coordinator.dashboard"))


@coordinator_bp.route("/internship/create", methods=["POST"])
@login_required
def create_internship():
    if current_user.role != "coordinator":
        abort(403)
    try:
        company_id = int(request.form.get("company_id"))
        duration = int(request.form.get("duration_days"))
        capacity = int(request.form.get("capacity"))
        company = db.session.get(Company, company_id)
        if not company or duration < 1 or capacity < 1:
            raise ValueError
    except (ValueError, TypeError):
        flash("Check company, duration, and capacity values.", "danger")
        return redirect(url_for("coordinator.dashboard"))

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    if not title or not description:
        flash("Title and description are required.", "danger")
        return redirect(url_for("coordinator.dashboard"))

    item = Internship(
        company_id=company_id,
        title=title,
        description=description,
        duration_days=duration,
        capacity=capacity,
        status="Open"
    )
    db.session.add(item)
    db.session.commit()
    flash("Internship opportunity created.", "success")
    return redirect(url_for("coordinator.dashboard"))


@coordinator_bp.route("/evaluation/<int:evaluation_id>/approve", methods=["POST"])
@login_required
def approve_evaluation(evaluation_id):
    if current_user.role != "university_supervisor":
        abort(403)

    evaluation = db.session.get(Evaluation, evaluation_id)
    if not evaluation:
        abort(404)
    if evaluation.status != "Submitted":
        flash("Only submitted evaluations can be approved.", "warning")
        return redirect(url_for("coordinator.dashboard"))
    if evaluation.training.status != "Active" or date.today() <= evaluation.training.end_date:
        flash("The training must still be active and its end date must have passed.", "warning")
        return redirect(url_for("coordinator.dashboard"))

    evaluation.status = "Approved"
    evaluation.training.status = "Completed"
    db.session.commit()
    flash("Evaluation approved; training marked completed.", "success")
    return redirect(url_for("coordinator.dashboard"))


@coordinator_bp.route("/evaluation/<int:evaluation_id>/revision", methods=["POST"])
@login_required
def return_evaluation_for_revision(evaluation_id):
    if current_user.role != "university_supervisor":
        abort(403)

    evaluation = db.session.get(Evaluation, evaluation_id)
    if not evaluation:
        abort(404)
    if evaluation.status != "Submitted":
        flash("Only submitted evaluations can be returned for revision.", "warning")
        return redirect(url_for("coordinator.dashboard"))

    evaluation.status = "NeedsRevision"
    db.session.commit()
    flash("Evaluation returned to the company supervisor for revision.", "success")
    return redirect(url_for("coordinator.dashboard"))
