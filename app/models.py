
from datetime import datetime, date
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(40), nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    address = db.Column(db.String(250))
    contact_email = db.Column(db.String(120))

    supervisors = db.relationship("User", backref="company", lazy=True)
    internships = db.relationship("Internship", backref="company", lazy=True)


class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey("company.id"), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    duration_days = db.Column(db.Integer, nullable=False)
    capacity = db.Column(db.Integer, nullable=False, default=1)
    status = db.Column(db.String(20), nullable=False, default="Open")

    # Training details
    category = db.Column(db.String(80), nullable=True)
    level = db.Column(db.String(40), nullable=True)
    format = db.Column(db.String(40), nullable=True)
    skills = db.Column(db.JSON, nullable=True)
    requirements = db.Column(db.JSON, nullable=True)

    applications = db.relationship("Application", backref="internship", lazy=True)


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    internship_id = db.Column(db.Integer, db.ForeignKey("internship.id"), nullable=False)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), nullable=False, default="Pending")

    student = db.relationship(
        "User",
        foreign_keys=[student_id],
        backref="applications"
    )

    training = db.relationship(
        "TrainingPeriod",
        backref="application",
        uselist=False
    )

    documents = db.relationship(
        "Document",
        backref="application",
        lazy=True
    )

    __table_args__ = (
        db.UniqueConstraint(
            "student_id",
            "internship_id",
            name="uq_student_internship"
        ),
    )


class TrainingPeriod(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    application_id = db.Column(
        db.Integer,
        db.ForeignKey("application.id"),
        unique=True,
        nullable=False
    )
    start_date = db.Column(db.Date, nullable=False, default=date.today)
    end_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="NotStarted")

    attendance = db.relationship("AttendanceRecord", backref="training", lazy=True)
    evaluation = db.relationship("Evaluation", backref="training", uselist=False)


class AttendanceRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    training_id = db.Column(db.Integer, db.ForeignKey("training_period.id"), nullable=False)
    date = db.Column(db.Date, nullable=False, default=date.today)
    status = db.Column(db.String(20), nullable=False)
    notes = db.Column(db.String(250))
    recorded_by = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    __table_args__ = (
        db.UniqueConstraint(
            "training_id",
            "date",
            name="uq_training_attendance_date"
        ),
    )


class Evaluation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    training_id = db.Column(
        db.Integer,
        db.ForeignKey("training_period.id"),
        unique=True,
        nullable=False
    )
    score = db.Column(db.Integer, nullable=False)
    comments = db.Column(db.Text)
    status = db.Column(db.String(30), nullable=False, default="Submitted")
    entered_by = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)


class Document(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    application_id = db.Column(db.Integer, db.ForeignKey("application.id"))
    file_name = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
