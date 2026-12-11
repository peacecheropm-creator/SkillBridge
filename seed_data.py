
from app import app
from extensions import db
from models import Skill, Resource, Project


with app.app_context():

    # =====================================
    # 1. CREATE SKILL CATEGORIES
    # =====================================

    skills_data = [
        {
            "name": "Web Development",
            "description": "Learn to build websites using HTML, CSS and Python.",
            "category": "Technology"
        },
        {
            "name": "Graphic Design",
            "description": "Learn visual communication and creative design.",
            "category": "Creative"
        },
        {
            "name": "Digital Marketing",
            "description": "Learn how to promote products and services online.",
            "category": "Business"
        },
        {
            "name": "Data Science & Analytics",
            "description": "Learn to analyse data, identify patterns and present useful insights.",
            "category": "Technology"
        }
    ]

    skills_by_name = {}

    for item in skills_data:

        skill = Skill.query.filter_by(name=item["name"]).first()

        if not skill:
            skill = Skill(**item)
            db.session.add(skill)
            db.session.flush()

        skills_by_name[item["name"]] = skill

        # =====================================
        # 2. ADD LEARNING RESOURCES
        # =====================================

        if item["name"] == "Web Development":
            resources = [
                {
                    "title": "HTML and CSS Basics",
                    "description": "An introduction to building websites.",
                    "url": "https://www.freecodecamp.org/"
                },
                {
                    "title": "Python Programming",
                    "description": "Learn the fundamentals of Python.",
                    "url": "https://www.python.org/about/gettingstarted/"
                }
            ]

        elif item["name"] == "Graphic Design":
            resources = [
                {
                    "title": "Canva Design School",
                    "description": "Explore design principles and creativity.",
                    "url": "https://www.canva.com/designschool/"
                }
            ]

        elif item["name"] == "Digital Marketing":
            resources = [
                {
                    "title": "Google Skillshop",
                    "description": "Explore digital marketing learning resources.",
                    "url": "https://skillshop.withgoogle.com/"
                }
            ]

        elif item["name"] == "Data Science & Analytics":
            resources = [
                {
                    "title": "Excel for Beginners",
                    "description": "Learn to organise and analyse information using spreadsheets.",
                    "url": "https://support.microsoft.com/excel"
                },
                {
                    "title": "Kaggle Learn",
                    "description": "Explore beginner courses in data analysis and Python.",
                    "url": "https://www.kaggle.com/learn"
                },
                {
                    "title": "Google Data Analytics",
                    "description": "Discover the basics of data analysis.",
                    "url": "https://grow.google/certificates/data-analytics/"
                }
            ]

        for resource_data in resources:

            existing = Resource.query.filter_by(
                title=resource_data["title"],
                skill_id=skill.id
            ).first()

            if not existing:
                resource = Resource(
                    title=resource_data["title"],
                    description=resource_data["description"],
                    url=resource_data["url"],
                    skill_id=skill.id
                )
                db.session.add(resource)

    # =====================================
    # 3. ADD PRACTICE PROJECTS
    # =====================================

    projects_data = [
        {
            "title": "Build a Personal Website",
            "description": (
                "Create a simple website introducing yourself. "
                "Include an About Me section, your interests and contact information. "
                "Practise using HTML and CSS."
            ),
            "difficulty": "Beginner",
            "skill": "Web Development"
        },
        {
            "title": "Design a Promotional Poster",
            "description": (
                "Design an attractive poster advertising an event, "
                "product or school activity. Practise colour selection, "
                "typography and layout."
            ),
            "difficulty": "Beginner",
            "skill": "Graphic Design"
        },
        {
            "title": "Create a Social Media Campaign",
            "description": (
                "Plan a short social media campaign for a small business. "
                "Create three post ideas and write captions that attract "
                "your intended audience."
            ),
            "difficulty": "Intermediate",
            "skill": "Digital Marketing"
        },
        {
            "title": "Analyse a Small Dataset",
            "description": (
                "Create a spreadsheet containing sample information, "
                "such as weekly sales or study hours. Organise the data, "
                "calculate totals and averages, and create a chart "
                "to present your findings."
            ),
            "difficulty": "Beginner",
            "skill": "Data Science & Analytics"
        }
    ]
    for item in projects_data:

        skill = skills_by_name[item["skill"]]

        existing_project = Project.query.filter_by(
            title=item["title"],
            skill_id=skill.id
        ).first()

        if not existing_project:
            project = Project(
                title=item["title"],
                description=item["description"],
                difficulty=item["difficulty"],
                skill_id=skill.id
            )

            db.session.add(project)

    # =====================================
    # 4. SAVE EVERYTHING
    # =====================================

    db.session.commit()

    print("SkillBridge data added successfully!")
    print("Four skill categories are now available.")
