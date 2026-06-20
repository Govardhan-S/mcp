"""Resume analysis utilities for Placement Preparation Assistant.

Provides `analyze_resume(file_path: str) -> str`.
"""
from typing import List
import re
import os


def _read_file(path: str) -> str:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Resume file not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()
    if not content:
        raise ValueError("Resume file is empty")
    return content


def _found_section(content: str, section: str) -> bool:
    pattern = rf"^{re.escape(section)}\s*:|\n{re.escape(section)}\s*:"
    return re.search(pattern, content, flags=re.IGNORECASE | re.MULTILINE) is not None


def _extract_emails(content: str) -> List[str]:
    return re.findall(r"[\w\.-]+@[\w\.-]+", content)


def analyze_resume(file_path: str) -> str:
    """Analyze the resume and return a formatted report string.

    Scoring weights:
    Email = 10
    Skills = 20
    Projects = 25
    Certifications = 15
    Internship = 20
    Name = 10
    Total = 100
    """
    try:
        content = _read_file(file_path)
    except Exception as e:
        return f"Error: {str(e)}"

    # Detect fields
    found_name = _found_section(content, "Name")
    emails = _extract_emails(content)
    found_email = len(emails) > 0
    found_skills = _found_section(content, "Skills")
    found_projects = _found_section(content, "Projects")
    found_cert = _found_section(content, "Certifications")
    found_intern = _found_section(content, "Internship") or _found_section(content, "Internships")

    # Scoring
    score = 0
    score += 10 if found_name else 0
    score += 10 if found_email else 0
    score += 20 if found_skills else 0
    score += 25 if found_projects else 0
    score += 15 if found_cert else 0
    score += 20 if found_intern else 0

    # Build report
    strengths = []
    improvements = []
    suggestions = []

    if found_skills:
        strengths.append("Skills section found")
    else:
        improvements.append("Skills section missing")
        suggestions.append("Add a clear Skills section listing technologies and tools")

    if found_projects:
        strengths.append("Projects section found")
    else:
        improvements.append("Projects section missing")
        suggestions.append("Add 1-3 projects with tech stack and short outcomes")

    if found_intern:
        strengths.append("Internship section found")
    else:
        improvements.append("Internship section missing")
        suggestions.append("Add internship experience or relevant course projects")

    if found_cert:
        strengths.append("Certifications section found")
    else:
        improvements.append("Certifications section missing")
        suggestions.append("Add relevant certifications or online course completions")

    if found_email:
        strengths.append("Contact email found")
    else:
        improvements.append("Email missing")
        suggestions.append("Add a professional email address")

    if found_name:
        strengths.append("Name found")
    else:
        improvements.append("Name missing")
        suggestions.append("Add your full name at the top of the resume")

    # Additional friendly suggestions
    suggestions.append("Add GitHub and LinkedIn profile links if available")

    # Format report
    report_lines = [
        "Resume Analysis Report",
        "======================",
        "",
        f"Resume Score: {score}/100",
        "",
    ]

    if strengths:
        report_lines.append("Strengths:")
        for s in strengths:
            report_lines.append(f"- {s}")
        report_lines.append("")

    if improvements:
        report_lines.append("Areas for Improvement:")
        for i in improvements:
            report_lines.append(f"- {i}")
        report_lines.append("")

    if suggestions:
        report_lines.append("Suggestions:")
        for s in suggestions:
            report_lines.append(f"- {s}")
        report_lines.append("")

    return "\n".join(report_lines)
