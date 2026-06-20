"""Skill gap analysis between resume and job description."""
from typing import List, Set
import os
import re


def _read_lines(path: str) -> List[str]:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        raise ValueError(f"File is empty: {path}")
    return lines


def _extract_skills_from_resume(lines: List[str]) -> Set[str]:
    skills = set()
    collecting = False
    for line in lines:
        if re.match(r"^Skills\s*:\s*$", line, flags=re.IGNORECASE):
            collecting = True
            continue
        if collecting:
            if re.match(r"^[A-Za-z].*:$", line):
                # next section
                break
            # split comma separated skills
            parts = re.split(r",|\\||;", line)
            for p in parts:
                token = p.strip()
                if token:
                    skills.add(token.lower())
    # fallback: if no explicit Skills: use all lines as tokens
    if not skills:
        for line in lines:
            parts = re.split(r",|\\||;", line)
            for p in parts:
                token = p.strip()
                if token and len(token) <= 30:
                    skills.add(token.lower())
    return skills


def _extract_skills_from_jd(lines: List[str]) -> Set[str]:
    skills = set()
    for line in lines:
        parts = re.split(r",|\\||;", line)
        for p in parts:
            token = p.strip()
            if token:
                skills.add(token.lower())
    return skills


def skill_gap(resume_path: str, jd_path: str) -> str:
    """Return a skill gap report comparing resume and job description."""
    try:
        resume_lines = _read_lines(resume_path)
    except Exception as e:
        return f"Error reading resume: {str(e)}"
    try:
        jd_lines = _read_lines(jd_path)
    except Exception as e:
        return f"Error reading job description: {str(e)}"

    resume_skills = _extract_skills_from_resume(resume_lines)
    jd_skills = _extract_skills_from_jd(jd_lines)

    matching = sorted({s.title() for s in resume_skills & jd_skills})
    missing = sorted({s.title() for s in jd_skills - resume_skills})

    match_percentage = 0
    try:
        if jd_skills:
            match_percentage = int(round(len(matching) / len(jd_skills) * 100))
    except Exception:
        match_percentage = 0

    recommendations = []
    for m in missing[:5]:
        recommendations.append(f"Learn {m}")

    report_lines = [
        "Skill Gap Report",
        "================",
        "",
        "Matching Skills:",
    ]
    if matching:
        for s in matching:
            report_lines.append(f"- {s}")
    else:
        report_lines.append("- (No matching skills found)")

    report_lines.extend(["", "Missing Skills:"])
    if missing:
        for s in missing:
            report_lines.append(f"- {s}")
    else:
        report_lines.append("- (No missing skills)")

    report_lines.extend(["", f"Match Percentage:", f"{match_percentage}%", ""])

    report_lines.append("Recommendations:")
    if recommendations:
        for r in recommendations:
            report_lines.append(f"- {r}")
    else:
        report_lines.append("- Keep improving existing skills and build projects")

    return "\n".join(report_lines)
