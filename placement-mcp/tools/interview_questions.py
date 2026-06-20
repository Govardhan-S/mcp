"""Interview question provider for supported roles.

Provides `get_interview_questions(role: str) -> str`.
"""
from typing import Dict, List


_QUESTIONS: Dict[str, Dict[str, List[str]]] = {
    "devops engineer": {
        "beginner": [
            "What is Linux?",
            "What is Docker?",
            "What is Git?",
            "Explain basic networking concepts.",
            "What is CI/CD?",
            "What is a container?",
            "How do you roll back a deployment?",
            "What is YAML?",
            "What is the purpose of a Dockerfile?",
            "What is the difference between git pull and git fetch?",
            "What is virtualization?",
            "What is systemctl used for?",
            "How do you check disk usage in Linux?",
            "What is SSH?",
            "What is a process in an OS?",
        ],
        "intermediate": [
            "Explain CI/CD in detail.",
            "Difference between Docker and VM.",
            "What is a Kubernetes Pod?",
            "How do you secure a Docker container?",
            "Explain rolling updates in Kubernetes.",
            "What is Infrastructure as Code?",
            "How do you monitor applications in production?",
            "Explain Docker Compose." ,
            "How do you design a CI pipeline?",
            "What is blue-green deployment?",
        ],
        "advanced": [
            "Explain Kubernetes Architecture.",
            "Explain Blue-Green Deployment.",
            "How would you design a fault-tolerant CI/CD system?",
            "How to manage secrets in production?",
            "Explain service meshes and their use cases.",
        ],
    },
    "data analyst": {
        "beginner": [
            "What is Python used for in data analysis?",
            "What is SQL?",
            "Explain basic statistics terms: mean, median, mode.",
            "What is a DataFrame?",
            "What is Excel used for?",
            "What is Pandas?",
            "How do you handle missing data?",
            "What is data cleaning?",
            "What is a pivot table?",
            "What is data visualization?",
            "What is variance?",
            "What is correlation?",
            "How to read a CSV in Python?",
            "What is NumPy used for?",
            "What is sampling?",
        ],
        "intermediate": [
            "Explain joins in SQL.",
            "How do you validate a model's performance?",
            "What is hypothesis testing?",
            "Explain groupby operations in Pandas.",
            "How do you optimize SQL queries?",
            "What is ETL?",
            "How to deal with outliers?",
            "Explain time-series basics.",
            "What is normalization?",
            "What is PCA?",
        ],
        "advanced": [
            "Explain advanced SQL window functions.",
            "How to design a reporting dashboard?",
            "How to handle very large datasets?",
            "Explain cross-validation strategies.",
            "Discuss A/B testing methodology.",
        ],
    },
    "python developer": {
        "beginner": [
            "What are Python data types?",
            "Explain lists and dictionaries.",
            "What is a function in Python?",
            "What is PEP8?",
            "How do you install packages?",
            "What is virtualenv?",
            "Explain exception handling.",
            "What is a module?",
            "How do you read a file in Python?",
            "What is list comprehension?",
            "What is the difference between == and is?",
            "What are lambda functions?",
            "What is a class?",
            "How do you debug Python code?",
            "What is unit testing?",
        ],
        "intermediate": [
            "Explain decorators.",
            "What is GIL?",
            "Explain asynchronous programming in Python.",
            "How do you build a REST API with Flask?",
            "What is ORM?",
            "How do you manage dependencies for projects?",
            "Explain deployment strategies for Python apps.",
            "How do you profile Python code?",
            "Explain context managers.",
            "How do you handle database migrations?",
        ],
        "advanced": [
            "Explain metaclasses.",
            "How to design scalable Python applications?",
            "How does garbage collection work in Python?",
            "Explain advanced concurrency patterns.",
            "How to secure a web application?",
        ],
    },
    "ai engineer": {
        "beginner": [
            "What is machine learning?",
            "What is supervised vs unsupervised learning?",
            "What is a neural network?",
            "What is overfitting?",
            "What are common evaluation metrics?",
            "What is a training dataset?",
            "What is an epoch?",
            "What is gradient descent?",
            "What is NLP?",
            "What is transfer learning?",
            "What is a confusion matrix?",
            "What is feature engineering?",
            "What is cross-validation?",
            "What is TensorFlow?",
            "What is PyTorch?",
        ],
        "intermediate": [
            "Explain loss functions.",
            "What is backpropagation?",
            "How do you fine-tune a model?",
            "Explain attention mechanism.",
            "What are transformers?",
            "How do you deploy an ML model?",
            "How to evaluate NLP models?",
            "Explain embedding vectors.",
            "What is hyperparameter tuning?",
            "What are common regularization techniques?",
        ],
        "advanced": [
            "Explain large language model architectures.",
            "How to optimize model inference at scale?",
            "Explain model distillation.",
            "How to design experiments for model comparison?",
            "What are challenges with productionizing ML systems?",
        ],
    },
}


def get_interview_questions(role: str) -> str:
    """Return formatted interview questions for the given role."""
    if not role or not isinstance(role, str):
        return "Error: role must be a non-empty string"

    key = role.strip().lower()
    if key not in _QUESTIONS:
        return (
            f"Error: Unsupported role '{role}'. Supported roles: DevOps Engineer, Data Analyst, "
            "Python Developer, AI Engineer"
        )

    q = _QUESTIONS[key]
    lines = [f"Interview Questions for {role}", "=======================================", ""]

    lines.append("BEGINNER")
    lines.append("")
    for i, ques in enumerate(q["beginner"], start=1):
        lines.append(f"{i}. {ques}")

    lines.append("")
    lines.append("INTERMEDIATE")
    lines.append("")
    for i, ques in enumerate(q["intermediate"], start=1):
        lines.append(f"{i}. {ques}")

    lines.append("")
    lines.append("ADVANCED")
    lines.append("")
    for i, ques in enumerate(q["advanced"], start=1):
        lines.append(f"{i}. {ques}")

    return "\n".join(lines)
