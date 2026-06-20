# Placement Preparation Assistant (Placement-MCP)

## Project Overview

Placement Preparation Assistant is a beginner-friendly MCP server built with the FastMCP Python SDK. The project is designed to help college students prepare for placements with:

- Resume analysis for common placement resume sections.
- Skill gap comparison between a resume and a job description.
- Role-based 8-week learning roadmaps.
- Interview question generation for beginner, intermediate, and advanced levels.

This project is suitable for college workshops, one-credit courses, and beginners learning MCP and Python tool design.

## Architecture and Key Components

The project is organized into a small server entrypoint and reusable tool modules under `tools/`. Each tool implements one capability with clear inputs and outputs.

### `server.py`

This is the MCP server entrypoint.

- Creates a FastMCP instance named `PlacementAssistant`.
- Registers four tools using the `@mcp.tool()` decorator.
- Uses a path fix so the `tools` package imports correctly even when the server is started from a different working directory.
- Exposes the following MCP tools:
  - `analyze_resume(file_path: str)`
  - `skill_gap(resume_path: str, jd_path: str)`
  - `generate_roadmap(role: str)`
  - `get_interview_questions(role: str)`
- Starts the MCP server when run as `python server.py`.

### `tools/resume_analyzer.py`

This tool reads a text resume and checks for the presence of key placement-focused sections:

- Name
- Email
- Skills
- Projects
- Certifications
- Internship

It computes a resume score out of 100 and returns a professional, formatted report with:

- Strengths
- Areas for improvement
- Suggestions for the student

The tool also handles missing files, empty resumes, and invalid paths gracefully.

### `tools/skill_gap.py`

This tool compares resume skills to a job description.

- Reads both resume and job description files.
- Extracts resume skills from the `Skills:` section if available.
- Reads job description skills as plain lines.
- Performs case-insensitive matching.
- Returns a report with:
  - Matching Skills
  - Missing Skills
  - Match Percentage
  - Recommendations

This keeps the skill-gap process simple and easy to understand for beginners.

### `tools/roadmap.py`

This tool stores predefined 8-week learning plans for four supported roles:

- DevOps Engineer
- Data Analyst
- Python Developer
- AI Engineer

It returns a week-by-week roadmap with beginner-friendly topics such as Linux fundamentals, Git, Docker, SQL, Pandas, Flask, machine learning, and transformers.

The tool also validates unsupported roles and returns a clear error message.

### `tools/interview_questions.py`

This tool provides structured interview questions for the same four roles.

For each role, it returns:

- 15 Beginner Questions
- 10 Intermediate Questions
- 5 Advanced Questions

The output is formatted with sections for `BEGINNER`, `INTERMEDIATE`, and `ADVANCED` questions.

## Files and Folder Structure

```text
placement-mcp/
├── server.py
├── tools/
│   ├── resume_analyzer.py
│   ├── skill_gap.py
│   ├── roadmap.py
│   └── interview_questions.py
├── resumes/
│   └── sample_resume.txt
├── jobs/
│   ├── devops.txt
│   ├── data_analyst.txt
│   ├── python_developer.txt
│   └── ai_engineer.txt
├── requirements.txt
├── README.md
├── claude_desktop_config_example.json
└── run_server.cmd
```

### Sample Data

- `resumes/sample_resume.txt` - a sample student resume used for testing the resume analyzer and skill gap tool.
- `jobs/*.txt` - job description skill lists for DevOps, Data Analyst, Python Developer, and AI Engineer.

### Optional Helper

- `run_server.cmd` - Windows wrapper that launches `server.py` with the virtual environment's `pythonw.exe`, avoiding a visible console window when used by desktop tools.

## Installation

1. Create a Python 3.11+ virtual environment.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running the MCP Server

From the `placement-mcp` directory, run:

```powershell
python server.py
```

If you prefer the helper wrapper on Windows, run:

```powershell
run_server.cmd
```

## Claude Desktop Integration

Use `claude_desktop_config_example.json` as a starting point when configuring Claude Desktop.

Example:

```json
{
  "mcpServers": {
    "placement-assistant": {
      "command": "d:/mcp/.venv/Scripts/pythonw.exe",
      "args": [
        "D:/mcp/placement-mcp/server.py"
      ]
    }
  }
}
```

Update the paths to match your environment. Restart Claude Desktop after editing the config file.

## Example Queries

- Analyze the sample resume:

```python
analyze_resume("resumes/sample_resume.txt")
```

- Compare the sample resume to the DevOps job description:

```python
skill_gap("resumes/sample_resume.txt", "jobs/devops.txt")
```

- Generate an 8-week roadmap for DevOps:

```python
generate_roadmap("DevOps Engineer")
```

- Get interview questions for AI Engineer:

```python
get_interview_questions("AI Engineer")
```

## Error Handling

The project includes user-friendly error handling for:

- Missing or invalid file paths
- Empty resume or job description files
- Unsupported roles
- Path import issues when the server is started from a different working directory

## Troubleshooting

- Ensure the virtual environment is activated before running the server.
- Confirm the `fastmcp` dependency is installed in the active environment.
- Restart Claude Desktop after updating configuration files.
- If `tools` cannot be imported, make sure `server.py` is launched from the `placement-mcp` project root or use the `run_server.cmd` wrapper.

## Learning Notes

This project is intentionally modular so learners can see how an MCP server works:

- `server.py` is the integration point for MCP tools.
- Each tool in `tools/` is focused on a single responsibility.
- Plain text sample data keeps the project simple and easy to extend.
- The project avoids external AI APIs and databases, making it ideal for classroom use.
