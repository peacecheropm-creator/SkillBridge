
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from config import Config
from extensions import db, login_manager, csrf
from models import User, Skill, Resource, Project, PortfolioItem


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialise extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "login"
    login_manager.login_message_category = "info"

    # ==============================
    # HOMEPAGE
    # ==============================

    @app.route("/")
    def home():
        return render_template("index.html")

    # ==============================
    # LEARN
    # ==============================

    @app.route("/learn")
    def learn():
        skills = Skill.query.order_by(Skill.name).all()

        return render_template("learn.html", skills=skills)

    # ==============================
    # PRACTISE
    # ==============================
    @app.route("/practise")
    def practise():
        projects = Project.query.order_by(Project.id).all()

        for project in projects:
            print(project.title, "-", project.skill.name)

        return render_template("practise.html", projects=projects)
    
    # ==============================
    # SHOWCASE
    # ==============================

    @app.route("/showcase", methods=["GET", "POST"])
    @login_required
    def showcase():

        if request.method == "POST":

            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            project_url = request.form.get("project_url", "").strip()

            if not title or not description:
                flash("Please fill in the project title and description.", "error")

            else:
                item = PortfolioItem(
                    user_id=current_user.id,
                    title=title,
                    description=description,
                    project_url=project_url or None
                )

                try:
                    db.session.add(item)
                    db.session.commit()

                    flash("Your project has been added to your showcase!", "success")
                    return redirect(url_for("showcase"))

                except Exception:
                    db.session.rollback()
                    flash("Something went wrong. Please try again.", "error")

        items = PortfolioItem.query.filter_by(
            user_id=current_user.id
        ).order_by(
            PortfolioItem.created_at.desc()
        ).all()

        return render_template("showcase.html", items=items)

    # ==============================
    # REGISTRATION
    # ==============================

    @app.route("/register", methods=["GET", "POST"])
    def register():

        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))

        if request.method == "POST":

            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            confirm_password = request.form.get("confirm_password", "")

            if not name or not email or not password or not confirm_password:
                flash("Please complete all fields.", "error")
                return render_template("register.html")

            if len(password) < 8:
                flash("Password must be at least 8 characters.", "error")
                return render_template("register.html")

            if password != confirm_password:
                flash("Passwords do not match.", "error")
                return render_template("register.html")

            existing_user = User.query.filter_by(email=email).first()

            if existing_user:
                flash("This email is already registered.", "error")
                return render_template("register.html")

            new_user = User(
                name=name,
                email=email,
                role="learner"
            )

            new_user.set_password(password)

            try:
                db.session.add(new_user)
                db.session.commit()

                flash("Account created successfully! Please log in.", "success")
                return redirect(url_for("login"))

            except Exception:
                db.session.rollback()
                flash("Something went wrong. Please try again.", "error")

        return render_template("register.html")

    # ==============================
    # LOGIN
    # ==============================

    @app.route("/login", methods=["GET", "POST"])
    def login():

        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))

        if request.method == "POST":

            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")

            user = User.query.filter_by(email=email).first()

            if user and user.check_password(password):

                login_user(user)

                flash(f"Welcome back, {user.name}!", "success")
                return redirect(url_for("dashboard"))

            flash("Incorrect email address or password.", "error")

        return render_template("login.html")

    # ==============================
    # USER DASHBOARD
    # ==============================

    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html")

    # ==============================
    # SETTINGS
    # ==============================

    @app.route("/settings", methods=["GET", "POST"])
    @login_required
    def settings():

        if request.method == "POST":

            form_type = request.form.get("form_type")

            # Update profile
            if form_type == "profile":

                name = request.form.get("name", "").strip()
                email = request.form.get("email", "").strip().lower()

                if not name or not email:
                    flash("Name and email are required.", "error")

                else:
                    existing_user = User.query.filter(
                        db.func.lower(User.email) == email
                    ).first()

                    if existing_user and existing_user.id != current_user.id:
                        flash("That email address is already in use.", "error")

                    else:
                        current_user.name = name
                        current_user.email = email

                        try:
                            db.session.commit()
                            flash("Your profile has been updated!", "success")
                        except Exception:
                            db.session.rollback()
                            flash("Could not update your profile. Please try again.", "error")

            # Change password
            elif form_type == "password":

                current_password = request.form.get("current_password", "")
                new_password = request.form.get("new_password", "")
                confirm_password = request.form.get("confirm_password", "")

                if not current_user.check_password(current_password):
                    flash("Your current password is incorrect.", "error")

                elif len(new_password) < 8:
                    flash("Your new password must be at least 8 characters.", "error")

                elif new_password != confirm_password:
                    flash("Your new passwords do not match.", "error")

                else:
                    current_user.set_password(new_password)

                    try:
                        db.session.commit()
                        flash("Your password has been changed successfully.", "success")
                    except Exception:
                        db.session.rollback()
                        flash("Could not change your password. Please try again.", "error")

        return render_template("settings.html")

    # ==============================
    # ADMIN DASHBOARD
    # ==============================

    @app.route("/admin")
    @login_required
    def admin_dashboard():

        # Only administrators can access this page
        if not current_user.is_admin:
            abort(403)

        total_users = User.query.count()
        total_skills = Skill.query.count()
        total_resources = Resource.query.count()
        total_projects = Project.query.count()
        total_portfolio_items = PortfolioItem.query.count()

        users = User.query.order_by(User.id.desc()).limit(10).all()

        latest_items = PortfolioItem.query.order_by(
            PortfolioItem.created_at.desc()
        ).limit(8).all()

        return render_template(
            "admin.html",
            total_users=total_users,
            total_skills=total_skills,
            total_resources=total_resources,
            total_projects=total_projects,
            total_portfolio_items=total_portfolio_items,
            users=users,
            latest_items=latest_items
        )

    # ==============================
    # LOGOUT
    # ==============================

    @app.route("/logout", methods=["POST"])
    @login_required
    def logout():

        logout_user()
        flash("You have logged out successfully.", "success")

        return redirect(url_for("home"))

    return app


# ==============================
# LOAD APPLICATION
# ==============================

app = create_app()


# ==============================
# USER LOADER
# ==============================

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ==============================
# CREATE DATABASE TABLES
# ==============================

with app.app_context():
    db.create_all()


# ==============================
# RUN APPLICATION
# ==============================

if __name__ == "__main__":
    app.run(debug=True, port=5001)
