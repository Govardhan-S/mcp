"""Generate 8-week learning roadmaps for supported roles."""
from typing import Dict


_ROADMAPS: Dict[str, list] = {
    "devops engineer": [
        "Linux Fundamentals",
        "Git and GitHub",
        "Docker",
        "Docker Compose",
        "Jenkins (CI/CD)",
        "Kubernetes Basics",
        "Infrastructure as Code: Terraform",
        "AWS Fundamentals",
    ],
    "data analyst": [
        "Python for Data Analysis",
        "SQL Basics",
        "Excel and Data Cleaning",
        "Pandas and NumPy",
        "Data Visualization (Matplotlib/Seaborn)",
        "Statistics Essentials",
        "Power BI / Tableau Basics",
        "Capstone: End-to-end Data Project",
    ],
    "python developer": [
        "Python Language Fundamentals",
        "Object-Oriented Programming",
        "Working with Packages and Virtualenv",
        "Web Development with Flask",
        "Web Development with Django",
        "REST APIs and Authentication",
        "Databases and SQL",
        "Testing, Debugging, and Deployment",
    ],
    "ai engineer": [
        "Python for ML",
        "Statistics and Linear Algebra Basics",
        "Machine Learning Fundamentals",
        "Deep Learning Basics (Neural Networks)",
        "NLP Basics",
        "Transformers and Fine-tuning",
        "PyTorch or TensorFlow Practical",
        "Large Models and Responsible AI",
    ],
}


def generate_roadmap(role: str) -> str:
    """Return an 8-week roadmap for a supported role.

    Role matching is case-insensitive. Returns a user-friendly error for
    unsupported roles.
    """
    if not role or not isinstance(role, str):
        return "Error: role must be a non-empty string"

    key = role.strip().lower()
    if key not in _ROADMAPS:
        return (
            f"Error: Unsupported role '{role}'. Supported roles: DevOps Engineer, Data Analyst, "
            "Python Developer, AI Engineer"
        )

    plan = _ROADMAPS[key]
    lines = [f"Role: {role}", ""]
    for i, item in enumerate(plan, start=1):
        lines.append(f"Week {i}")
        lines.append(item)
        lines.append("")

    return "\n".join(lines).strip()
