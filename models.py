
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db


# =====================================
# 1. USER MODEL
# =====================================

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False,
        index=True
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    bio = db.Column(
        db.Text,
        nullable=True
    )

    # User role: learner or admin
    role = db.Column(
        db.String(20),
        nullable=False,
        default="learner"
    )

    # Relationships
    progress_records = db.relationship(
        "Progress",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    portfolio_items = db.relationship(
        "PortfolioItem",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    # Password security
    def set_password(self, password):
        self.password_hash = generate_password_hash(
            password,
            method="pbkdf2:sha256"
        )

    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )

    # Check whether user is an administrator
    @property
    def is_admin(self):
        return self.role == "admin"

    def __repr__(self):
        return f"<User {self.email}>"


# =====================================
# 2. SKILL MODEL
# =====================================

class Skill(db.Model):

    __tablename__ = "skills"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    category = db.Column(
        db.String(100),
        nullable=False
    )

    resources = db.relationship(
        "Resource",
        backref="skill",
        lazy=True,
        cascade="all, delete-orphan"
    )

    projects = db.relationship(
        "Project",
        backref="skill",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Skill {self.name}>"


# =====================================
# 3. RESOURCE MODEL
# =====================================

class Resource(db.Model):

    __tablename__ = "resources"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    url = db.Column(
        db.String(500),
        nullable=False
    )

    skill_id = db.Column(
        db.Integer,
        db.ForeignKey("skills.id"),
        nullable=False
    )

    progress_records = db.relationship(
        "Progress",
        backref="resource",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Resource {self.title}>"


# =====================================
# 4. PROJECT MODEL
# =====================================

class Project(db.Model):

    __tablename__ = "projects"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    difficulty = db.Column(
        db.String(30),
        nullable=False
    )

    skill_id = db.Column(
        db.Integer,
        db.ForeignKey("skills.id"),
        nullable=False
    )

    __table_args__ = (
        db.CheckConstraint(
            "difficulty IN ('Beginner', 'Intermediate', 'Advanced')",
            name="valid_project_difficulty"
        ),
    )

    def __repr__(self):
        return f"<Project {self.title}>"


# =====================================
# 5. PROGRESS MODEL
# =====================================

class Progress(db.Model):

    __tablename__ = "progress"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    resource_id = db.Column(
        db.Integer,
        db.ForeignKey("resources.id"),
        nullable=False
    )

    completed = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "resource_id",
            name="unique_user_resource_progress"
        ),
    )

    def __repr__(self):
        return f"<Progress User {self.user_id}>"


# =====================================
# 6. PORTFOLIO ITEM MODEL
# =====================================

class PortfolioItem(db.Model):

    __tablename__ = "portfolio_items"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("projects.id"),
        nullable=True
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    project_url = db.Column(
        db.String(500),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now(),
        nullable=False
    )

    def __repr__(self):
        return f"<PortfolioItem {self.title}>"

