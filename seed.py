from app import app
from models import db, Organization, Job

with app.app_context():
    # Clear existing data
    db.drop_all()
    db.create_all()

    # Add organizations
    org1 = Organization(name="Conservative Policy Group", website="https://conpolicy.org", description="Focuses on policy research")
    org2 = Organization(name="Young Conservatives Network", website="https://ycn.org", description="Networking for young conservatives")
    db.session.add_all([org1, org2])
    db.session.commit()

    # Add jobs
    job1 = Job(title="Policy Research Intern", location="Washington, DC", category="Internship", job_type="Policy", description="Assist with policy research and reports.", application_link="https://conpolicy.org/jobs/1", organization=org1)
    job2 = Job(title="Communications Assistant", location="New York, NY", category="Full-time", job_type="Communications", description="Support media outreach and social media.", application_link="https://ycn.org/jobs/2", organization=org2)
    db.session.add_all([job1, job2])
    db.session.commit()

print("Database seeded successfully!")
