
import os
import uuid
import zipfile
from pathlib import Path
from flask import Blueprint, jsonify, request, current_app
from flask_login import login_required, current_user
from flask_wtf.csrf import generate_csrf
from werkzeug.utils import secure_filename
from app import db
from app.models import Internship, Application, Document, Company

api_bp = Blueprint("api", __name__)
ALLOWED_EXTENSIONS = {"pdf", "doc", "docx"}


def allowed_cv(file):
    name = secure_filename(file.filename or "")
    ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""

    if ext not in ALLOWED_EXTENSIONS:
        return False

    head = file.stream.read(8)
    file.stream.seek(0)

    if ext == "pdf":
        return head.startswith(b"%PDF-")

    if ext == "doc":
        return head.startswith(bytes.fromhex("D0CF11E0A1B11AE1"))

    if ext == "docx":
        try:
            with zipfile.ZipFile(file.stream) as zf:
                return (
                    "[Content_Types].xml" in zf.namelist()
                    and "word/document.xml" in zf.namelist()
                )
        except (zipfile.BadZipFile, OSError):
            return False

    return False


@api_bp.get("/csrf")
def csrf_token():
    return jsonify({"csrf_token": generate_csrf()})


@api_bp.get("/me")
@login_required
def me():
    return jsonify({
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role,
        "company_id": current_user.company_id
    })


@api_bp.get("/internships")
def internships():
    items = Internship.query.filter_by(status="Open").order_by(
        Internship.id.desc()
    ).all()

    return jsonify([
        {
            "id": x.id,
            "title": x.title,
            "description": x.description,
            "duration_days": x.duration_days,
            "capacity": x.capacity,
            "company": x.company.name,
            "company_id": x.company_id,
            "category": x.category or "General",
            "level": x.level or "Not specified",
            "format": x.format or "Not specified",
            "skills": x.skills or [],
            "requirements": x.requirements or []
        }
        for x in items
    ])


@api_bp.get("/companies")
def companies():
    result = []

    for company in Company.query.order_by(Company.name.asc()).all():
        openings = Internship.query.filter_by(
            company_id=company.id,
            status="Open"
        ).all()

        result.append({
            "id": company.id,
            "name": company.name,
            "type": company.address or "Company",
            "initials": "".join(
                part[0] for part in company.name.split()[:3]
            ).upper(),
            "description": "Explore training opportunities from this company.",
            "openTracks": [
                {
                    "id": x.id,
                    "title": x.title,
                    "duration": f"{x.duration_days} days",
                    "req": x.description
                }
                for x in openings
            ]
        })

    return jsonify(result)


@api_bp.get("/my-applications")
@login_required
def my_applications():
    if current_user.role != "student":
        return jsonify({"error": "forbidden"}), 403

    items = Application.query.filter_by(
        student_id=current_user.id
    ).order_by(Application.applied_at.desc()).all()

    return jsonify([
        {
            "id": x.id,
            "internship_id": x.internship_id,
            "internship_title": x.internship.title,
            "status": x.status,
            "applied_at": (
                x.applied_at.isoformat() if x.applied_at else None
            )
        }
        for x in items
    ])


@api_bp.post("/apply/<int:internship_id>")
@login_required
def apply(internship_id):
    if current_user.role != "student":
        return jsonify({
            "error": "Only student accounts can apply."
        }), 403

    internship = db.session.get(Internship, internship_id)

    if not internship or internship.status != "Open":
        return jsonify({
            "error": "This opportunity is not available."
        }), 404

    cv = request.files.get("cv")

    if not cv or not cv.filename:
        return jsonify({"error": "Please attach your CV."}), 400

    if not allowed_cv(cv):
        return jsonify({
            "error": "CV must be a valid PDF, DOC, or DOCX file."
        }), 400

    if Application.query.filter_by(
        student_id=current_user.id,
        internship_id=internship_id
    ).first():
        return jsonify({
            "error": "You have already applied to this opportunity."
        }), 409

    application = Application(
        student_id=current_user.id,
        internship_id=internship_id
    )

    db.session.add(application)
    db.session.flush()

    upload_dir = Path(current_app.instance_path) / "cv_uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)

    ext = secure_filename(cv.filename).rsplit(".", 1)[-1].lower()
    stored_name = f"{uuid.uuid4().hex}.{ext}"
    destination = upload_dir / stored_name

    cv.stream.seek(0)
    cv.save(destination)

    db.session.add(Document(
        user_id=current_user.id,
        application_id=application.id,
        file_name=secure_filename(cv.filename),
        file_path=str(destination)
    ))

    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        destination.unlink(missing_ok=True)
        raise

    return jsonify({
        "message": "Your application and CV were submitted successfully.",
        "application_id": application.id
    }), 201
