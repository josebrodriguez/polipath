from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Organization table
class Organization(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    website = db.Column(db.String(200), nullable=True)
    description = db.Column(db.Text, nullable=True)

    jobs = db.relationship('Job', backref='organization', lazy=True)

# Job table
class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=True)
    category = db.Column(db.String(100), nullable=True) # Internship, Fellowship, Full-time, Volunteering, etc.
    job_type = db.Column(db.String(50), nullable=True) # Policy, Tech, Comms, etc.
    description = db.Column(db.Text, nullable=True)
    application_link = db.Column(db.String(200), nullable=True)

    organization_id = db.Column(db.Integer, db.ForeignKey('organization.id'), nullable=False)

