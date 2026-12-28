from datetime import date

from django.db import migrations


EDUCATION = [
    {
        "level": "btech",
        "qualification": "B.Tech",
        "institution": "West Godavari Institute of Engineering",
        "field_of_study": "Computer Science and Engineering",
        "start_year": 2022,
        "end_year": 2026,
        "result": "CGPA: 7.0",
        "order": 0,
    },
    {
        "level": "intermediate",
        "qualification": "Intermediate",
        "institution": "Sri Vani Junior College",
        "field_of_study": "MPC",
        "start_year": 2020,
        "end_year": 2022,
        "result": "GPA: 6.1",
        "order": 1,
    },
    {
        "level": "class_x",
        "qualification": "Class X",
        "institution": "ZPP High School",
        "field_of_study": "",
        "start_year": 2019,
        "end_year": 2020,
        "result": "GPA: 8.2",
        "order": 2,
    },
]

SKILLS = [
    ("Programming Languages", ["Python", "JavaScript", "SQL"]),
    ("Frontend", ["HTML5", "CSS3", "Bootstrap", "React.js"]),
    ("Backend", ["Django", "Django REST Framework", "REST APIs"]),
    ("Databases", ["MySQL", "SQLite", "MongoDB"]),
    ("Libraries & Tools", ["NumPy", "Pandas", "Matplotlib", "Git", "GitHub", "VS Code", "Basic AWS"]),
    ("Soft Skills", ["Problem Solving", "Teamwork", "Leadership", "Adaptability"]),
]

PROJECTS = [
    {
        "slug": "protecting-online-transactions",
        "title": "Protecting Online Transactions",
        "summary": "A final-year team project focused on protecting online transactions through web development and machine-learning analysis.",
        "description": (
            "Led a five-member team to develop a system focused on protecting online transactions. "
            "Built frontend and backend components using HTML and Python Django, used SQLite for data management, "
            "and applied Weka machine-learning techniques for security analysis."
        ),
        "project_date": date(2026, 1, 1),
        "technologies": ["HTML", "CSS", "JavaScript", "Python", "Django", "SQLite", "Weka"],
        "role": "Team leader · 5 members",
        "cover_image": "projects/online-transactions1.png",
        "github_url": "https://github.com/Sudheer-tech99/Protect-Online-Transactions.git",
        "live_url": "https://protect-online-transactions.onrender.com/",
        "order": 0,
        "gallery": [
            ("projects/online-transactions1.png", "Online transaction project screen 1", "Project overview"),
            ("projects/online-transactions2.png", "Online transaction project screen 2", "Project screen 2"),
            ("projects/online-transactions3.png", "Online transaction project screen 3", "Project screen 3"),
            ("projects/online-transactions4.png", "Online transaction project screen 4", "Project screen 4"),
            ("projects/online-transactions5.png", "Online transaction project screen 5", "Project screen 5"),
        ],
    },
    {
        "slug": "sudheer-portfolio",
        "title": "Personal Portfolio Website",
        "summary": "A responsive Django portfolio with a contact form, resume download, and project showcase.",
        "description": (
            "Built and deployed a responsive portfolio website using Python, Django, HTML, CSS, Bootstrap, and JavaScript. "
            "The site includes a contact form, resume download, and project showcase."
        ),
        "project_date": date(2026, 1, 1),
        "technologies": ["Python", "Django", "HTML", "CSS", "Bootstrap", "JavaScript"],
        "role": "Personal project",
        "cover_image": "projects/portfolio-website.jpg",
        "github_url": "https://github.com/Sudheer-tech99/sudheer-portfolio.git",
        "live_url": "https://sudheer-portfolio-437k.onrender.com/",
        "order": 1,
        "gallery": [],
    },
]


def seed_content(apps, schema_editor):
    Education = apps.get_model("portfolio", "Education")
    SkillCategory = apps.get_model("portfolio", "SkillCategory")
    Skill = apps.get_model("portfolio", "Skill")
    Project = apps.get_model("portfolio", "Project")
    ProjectImage = apps.get_model("portfolio", "ProjectImage")
    database = schema_editor.connection.alias

    for values in EDUCATION:
        Education.objects.using(database).get_or_create(level=values["level"], defaults=values)

    for order, (name, names) in enumerate(SKILLS):
        category, _ = SkillCategory.objects.using(database).get_or_create(name=name, defaults={"order": order})
        for skill_order, skill_name in enumerate(names):
            Skill.objects.using(database).get_or_create(
                category=category, name=skill_name, defaults={"order": skill_order}
            )

    for values in PROJECTS:
        project_values = {key: value for key, value in values.items() if key != "gallery"}
        project, _ = Project.objects.using(database).get_or_create(slug=values["slug"], defaults=project_values)
        for image, alt_text, caption in values["gallery"]:
            ProjectImage.objects.using(database).get_or_create(
                project=project,
                image=image,
                defaults={"alt_text": alt_text, "caption": caption},
            )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_education_project_skillcategory_projectimage_skill")]
    operations = [migrations.RunPython(seed_content, migrations.RunPython.noop)]
