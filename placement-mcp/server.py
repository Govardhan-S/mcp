from typing import Any
import os
import sys
from mcp.server.fastmcp import FastMCP

# Ensure the project root is on sys.path so `tools` imports work
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from tools import resume_analyzer, skill_gap as skill_gap_tool, roadmap as roadmap_tool, interview_questions


mcp = FastMCP("PlacementAssistant")


@mcp.tool()
def analyze_resume(file_path: str) -> str:
    """Analyze a resume text file and return a professional report.

    Returns a formatted string report. Errors are returned as messages.
    """
    try:
        return resume_analyzer.analyze_resume(file_path)
    except Exception as e:  # defensive
        return f"Error analyzing resume: {str(e)}"


@mcp.tool()
def skill_gap(resume_path: str, jd_path: str) -> str:
    """Compare resume and job description and return a skill gap report."""
    try:
        return skill_gap_tool.skill_gap(resume_path, jd_path)
    except Exception as e:  # defensive
        return f"Error computing skill gap: {str(e)}"


@mcp.tool()
def generate_roadmap(role: str) -> str:
    """Generate an 8-week learning roadmap for the requested role."""
    try:
        return roadmap_tool.generate_roadmap(role)
    except Exception as e:  # defensive
        return f"Error generating roadmap: {str(e)}"


@mcp.tool()
def get_interview_questions(role: str) -> str:
    """Return beginner/intermediate/advanced interview questions for a role."""
    try:
        return interview_questions.get_interview_questions(role)
    except Exception as e:  # defensive
        return f"Error retrieving interview questions: {str(e)}"


if __name__ == "__main__":
    mcp.run()
