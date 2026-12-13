
from app import create_app
from app.models import db

app = create_app()


@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Database tables created.")


@app.cli.command("seed")
def seed():
    from app.models import User, Company, Internship

    db.create_all()

    # Demo accounts
    accounts = [
        ("Demo Student", "student@interntrack.com", "student"),
        ("Training Coordinator", "coordinator@interntrack.com", "coordinator"),
        ("University Supervisor", "university@interntrack.com", "university_supervisor"),
    ]

    for name, email, role in accounts:
        user = User.query.filter_by(email=email).first()
        if not user:
            user = User(name=name, email=email, role=role)
            user.set_password("123456")
            db.session.add(user)

    # Companies and sample training programs
    companies_data = [
        {
            "name": "Vodafone Egypt",
            "address": "Cairo, Egypt",
            "email": "careers@vodafone.com"
        },
        {
            "name": "Orange Egypt",
            "address": "Cairo, Egypt",
            "email": "careers@orange.com"
        },
        {
            "name": "e& Egypt",
            "address": "Cairo, Egypt",
            "email": "careers@eand.com"
        },
        {
            "name": "WE",
            "address": "Cairo, Egypt",
            "email": "careers@te.eg"
        },
        {
            "name": "CIB",
            "address": "Cairo, Egypt",
            "email": "careers@cibeg.com"
        },
        {
            "name": "QNB Egypt",
            "address": "Cairo, Egypt",
            "email": "careers@qnb.com.eg"
        },
        {
            "name": "Valeo",
            "address": "Cairo, Egypt",
            "email": "careers@valeo.com"
        },
        {
            "name": "ITWorx",
            "address": "Cairo, Egypt",
            "email": "careers@itworx.com"
        },
        {
            "name": "Tech Solutions",
            "address": "Assiut, Egypt",
            "email": "contact@techsolutions.com"
        }
    ]

    companies = {}

    for item in companies_data:
        company = Company.query.filter_by(name=item["name"]).first()

        if not company:
            company = Company(
                name=item["name"],
                address=item["address"],
                contact_email=item["email"]
            )
            db.session.add(company)
            db.session.flush()

        companies[item["name"]] = company

    # Company supervisor demo account
    company = companies["Tech Solutions"]

    supervisor = User.query.filter_by(
        email="company@interntrack.com"
    ).first()

    if not supervisor:
        supervisor = User(
            name="Company Supervisor",
            email="company@interntrack.com",
            role="company_supervisor",
            company_id=company.id
        )
        supervisor.set_password("123456")
        db.session.add(supervisor)

    internships_data = [
        {
            "company": "Vodafone Egypt",
            "title": "Software Development Intern",
            "description": "Sample training program covering software development fundamentals and practical programming tasks.",
            "duration": 60,
            "capacity": 20,
            "category": "Software Development",
            "level": "Beginner",
            "format": "Hybrid",
            "skills": ["Python", "Programming", "Problem Solving"],
            "requirements": ["Basic programming knowledge", "Computer Science student"]
        },
        {
            "company": "Orange Egypt",
            "title": "Network Engineering Intern",
            "description": "Sample training program introducing networking concepts and telecommunications systems.",
            "duration": 45,
            "capacity": 15,
            "category": "Networking",
            "level": "Beginner",
            "format": "On-site",
            "skills": ["Networking", "CCNA Basics", "Communication"],
            "requirements": ["Basic networking knowledge", "Engineering or CS student"]
        },
        {
            "company": "e& Egypt",
            "title": "Data Analysis Intern",
            "description": "Sample training program focused on data analysis and business insights.",
            "duration": 45,
            "capacity": 15,
            "category": "Data Science",
            "level": "Intermediate",
            "format": "Hybrid",
            "skills": ["Python", "SQL", "Excel"],
            "requirements": ["Basic Python knowledge", "Basic statistics"]
        },
        {
            "company": "WE",
            "title": "Cybersecurity Intern",
            "description": "Sample introductory cybersecurity training with security fundamentals.",
            "duration": 30,
            "capacity": 10,
            "category": "Cybersecurity",
            "level": "Beginner",
            "format": "On-site",
            "skills": ["Networking", "Linux", "Security Basics"],
            "requirements": ["Basic computer networks knowledge"]
        },
        {
            "company": "CIB",
            "title": "Banking Technology Intern",
            "description": "Sample training program introducing financial technology and digital banking.",
            "duration": 30,
            "capacity": 10,
            "category": "FinTech",
            "level": "Intermediate",
            "format": "On-site",
            "skills": ["Excel", "Analytical Thinking", "Communication"],
            "requirements": ["Business or Computer Science student"]
        },
        {
            "company": "QNB Egypt",
            "title": "Business Intelligence Intern",
            "description": "Sample training program covering reporting and business intelligence fundamentals.",
            "duration": 45,
            "capacity": 12,
            "category": "Data Analysis",
            "level": "Intermediate",
            "format": "Hybrid",
            "skills": ["SQL", "Power BI", "Excel"],
            "requirements": ["Basic data analysis knowledge"]
        },
        {
            "company": "Valeo",
            "title": "Embedded Software Intern",
            "description": "Sample training program introducing embedded systems and automotive software.",
            "duration": 60,
            "capacity": 15,
            "category": "Embedded Systems",
            "level": "Intermediate",
            "format": "On-site",
            "skills": ["C", "C++", "Microcontrollers"],
            "requirements": ["Programming fundamentals", "Basic electronics"]
        },
        {
            "company": "ITWorx",
            "title": "Frontend Development Intern",
            "description": "Sample training program covering modern web development fundamentals.",
            "duration": 45,
            "capacity": 15,
            "category": "Web Development",
            "level": "Beginner",
            "format": "Hybrid",
            "skills": ["HTML", "CSS", "JavaScript"],
            "requirements": ["Basic HTML and CSS knowledge"]
        },
        {
            "company": "Tech Solutions",
            "title": "Python Backend Intern",
            "description": "Introductory internship in Python, Flask and database development.",
            "duration": 30,
            "capacity": 5,
            "category": "Backend Development",
            "level": "Beginner",
            "format": "On-site",
            "skills": ["Python", "Flask", "SQL"],
            "requirements": ["Basic Python knowledge"]
        }
    ]

    added = 0

    for item in internships_data:
        existing = Internship.query.filter_by(
            company_id=companies[item["company"]].id,
            title=item["title"]
        ).first()

        if existing:
            continue

        internship = Internship(
            company_id=companies[item["company"]].id,
            title=item["title"],
            description=item["description"],
            duration_days=item["duration"],
            capacity=item["capacity"],
            status="Open",
            category=item["category"],
            level=item["level"],
            format=item["format"],
            skills=item["skills"],
            requirements=item["requirements"]
        )

        db.session.add(internship)
        added += 1

    db.session.commit()

    print("Seed completed successfully!")
    print(f"Companies available: {len(companies)}")
    print(f"New internships added: {added}")
    print("Demo account password: 123456")
    print("Note: Training programs are sample/demo listings, not confirmed company vacancies.")


if __name__ == "__main__":
    app.run(debug=True)
