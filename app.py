from flask import Flask, render_template, request, abort, redirect, url_for
from models import db, Organization, Job
import os

app = Flask(__name__)

# SQLAlchemy configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///polipath.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    search_query = request.args.get('q', '')
    location_filter = request.args.get('location', '')
    category_filter = request.args.get('category', '')
    type_filter = request.args.get('type', '')

    jobs = Job.query
    if search_query:
        jobs = jobs.filter(Job.title.ilike(f'%{search_query}%') | Job.description.ilike(f'%{search_query}%'))
    if location_filter:
        jobs = jobs.filter(Job.location.ilike(f'%{location_filter}%'))
    if category_filter:
        jobs = jobs.filter(Job.category == category_filter)
    if type_filter:
        jobs = jobs.filter(Job.job_type == type_filter)

    jobs = jobs.all()

    # For filter dropdowns, get distinct values
    locations = [loc[0] for loc in db.session.query(Job.location).distinct().all() if loc[0]]
    categories = [cat[0] for cat in db.session.query(Job.category).distinct().all() if cat[0]]
    types = [t[0] for t in db.session.query(Job.job_type).distinct().all() if t[0]]

    return render_template(
        "index.html",
        jobs=jobs,
        search_query=search_query,
        location_filter=location_filter,
        category_filter=category_filter,
        type_filter=type_filter,
        locations=locations,
        categories=categories,
        types=types
    )

@app.route("/job/<int:job_id>")
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    return render_template("job_detail.html", job=job)

@app.route("/admin")
def admin():
    jobs = Job.query.all()
    organizations = Organization.query.all()
    return render_template("admin.html", jobs=jobs, organizations=organizations)

@app.route("/admin/add-organization", methods=["GET", "POST"])
def add_organization():
    if request.method == "POST":
        name = request.form.get("name")
        website = request.form.get("website")
        description = request.form.get("description")

        org = Organization(name=name, website=website, description=description)
        db.session.add(org)
        db.session.commit()
        return redirect(url_for("admin"))
    return render_template("add_organization.html")

@app.route("/admin/add-job", methods=["GET", "POST"])
def add_job():
    organizations = Organization.query.all()
    if request.method == "POST":
        title = request.form.get("title")
        location = request.form.get("location")
        category = request.form.get("category")
        job_type = request.form.get("job_type")
        description = request.form.get("description")
        application_link = request.form.get("application_link")
        organization_id = request.form.get("organization_id")

        job = Job(title=title, location=location, category=category, job_type=job_type,
                  description=description, application_link=application_link, organization_id=organization_id)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for("admin"))
    return render_template("add_job.html", organizations=organizations)

if __name__ == "__main__":
    app.run(debug=True)