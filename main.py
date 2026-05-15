import datetime
import os
import re
import sqlite3
from flask import Flask, redirect, render_template, request, url_for

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "onboarding.db")

app = Flask(__name__, template_folder="templates", static_folder="static")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT,
            readme_text TEXT,
            requirements_text TEXT,
            package_json_text TEXT,
            dockerfile_text TEXT,
            compose_text TEXT,
            cicd_text TEXT,
            folder_tree_text TEXT,
            handoff_notes TEXT,
            project_summary TEXT,
            detected_stack TEXT,
            important_files TEXT,
            likely_run_commands TEXT,
            dependency_notes TEXT,
            environment_notes TEXT,
            docker_notes TEXT,
            cicd_notes TEXT,
            risks TEXT,
            missing_info TEXT,
            first_checks TEXT,
            team_questions TEXT,
            personal_notes TEXT,
            created_at TEXT,
            updated_at TEXT
        )
        """
    )
    conn.commit()
    conn.close()


# Rule-based parsing for onboarding analysis

def analyze_project(data):
    readme = data.get("readme_text", "") or ""
    requirements = data.get("requirements_text", "") or ""
    package_json = data.get("package_json_text", "") or ""
    dockerfile = data.get("dockerfile_text", "") or ""
    compose = data.get("compose_text", "") or ""
    cicd = data.get("cicd_text", "") or ""
    folder_tree = data.get("folder_tree_text", "") or ""

    detected = []
    important_files = []
    likely_commands = []
    dependency_notes = []
    environment_notes = []
    docker_notes = []
    cicd_notes = []
    risks = []
    missing_info = []
    first_checks = []
    team_questions = []

    lower_readme = readme.lower()
    lower_requirements = requirements.lower()
    lower_package = package_json.lower()
    lower_compose = compose.lower()
    lower_cicd = cicd.lower()
    lower_folder = folder_tree.lower()

    if "flask" in lower_requirements:
        detected.append("Python / Flask")
    if "django" in lower_requirements:
        detected.append("Python / Django")
    if "fastapi" in lower_requirements:
        detected.append("Python / FastAPI")
    if "react" in lower_package:
        detected.append("React")
    if "vite" in lower_package:
        detected.append("React / Vite")
    if "express" in lower_package:
        detected.append("Node / Express")
    if dockerfile.strip():
        detected.append("Docker")
    if "services:" in lower_compose:
        detected.append("Docker Compose")
    if "github" in lower_cicd or "actions" in lower_cicd:
        detected.append("GitHub Actions")
    if "jenkins" in lower_cicd:
        detected.append("Jenkins")

    if not detected:
        detected.append("Unknown stack")

    if "readme" in lower_folder:
        important_files.append("README")
    if "requirements.txt" in lower_folder or lower_requirements:
        important_files.append("requirements.txt")
    if "package.json" in lower_folder or lower_package:
        important_files.append("package.json")
    if "dockerfile" in lower_folder or dockerfile.strip():
        important_files.append("Dockerfile")
    if "docker-compose" in lower_folder or "services:" in lower_compose:
        important_files.append("docker-compose.yml")
    if ".github/workflows" in lower_folder or "actions" in lower_cicd:
        important_files.append(".github/workflows")
    if "src" in lower_folder:
        important_files.append("src/")
    if "pyproject.toml" in lower_folder:
        important_files.append("pyproject.toml")

    if "npm install" in lower_readme:
        likely_commands.append("npm install")
    if "npm run dev" in lower_readme:
        likely_commands.append("npm run dev")
    if "pip install" in lower_readme or lower_requirements:
        likely_commands.append("pip install -r requirements.txt")
    if "flask run" in lower_readme or "python main.py" in lower_readme:
        likely_commands.append("flask run --host=0.0.0.0 --port=5000")
    if "docker compose up" in lower_readme or "docker-compose up" in lower_readme:
        likely_commands.append("docker compose up")
    if "npm start" in lower_readme:
        likely_commands.append("npm start")

    if lower_requirements:
        dependency_notes.append("Dependencies are declared in requirements.txt.")
    if lower_package:
        dependency_notes.append("Node dependencies appear in package.json.")
    if "poetry" in lower_folder or "pyproject.toml" in lower_folder:
        dependency_notes.append("Project may use Poetry/pyproject.toml.")
    if not lower_requirements and not lower_package:
        dependency_notes.append("No dependency manifest was detected.")

    env_clues = re.search(r"\b(env|environment|dotenv|export|set\s+\w+)=", lower_readme + lower_folder + lower_compose + lower_cicd)
    if env_clues:
        environment_notes.append("Some environment variable usage was detected.")
    else:
        environment_notes.append("No clear environment variable pattern was found.")
        missing_info.append("Environment variables may be unknown.")

    if dockerfile.strip():
        docker_notes.append("Dockerfile is present, so containerization is likely supported.")
    else:
        docker_notes.append("No Dockerfile content detected.")
    if "services:" in lower_compose:
        docker_notes.append("Docker Compose is referenced and may orchestrate the application.")

    if "github" in lower_cicd or "actions" in lower_cicd:
        cicd_notes.append("GitHub Actions workflow was detected.")
    if "jenkins" in lower_cicd:
        cicd_notes.append("Jenkins pipeline references were detected.")
    if not cicd.strip():
        cicd_notes.append("No CI/CD configuration information was provided.")
        missing_info.append("CI/CD documentation may be missing.")

    if not lower_readme.strip():
        missing_info.append("README/documentation may be missing.")
    if not lower_folder.strip():
        missing_info.append("Folder structure information is missing.")

    if "TODO" in readme or "todo" in readme:
        risks.append("There are TODO items in README or documentation.")
    if "deprecated" in lower_requirements or "deprecated" in lower_readme:
        risks.append("The project may depend on deprecated packages.")
    if not lower_requirements and not lower_package:
        risks.append("Dependency management is unclear.")

    if dockerfile.strip() and not lower_compose:
        first_checks.append("Confirm whether Docker Compose is needed in addition to Dockerfile.")
    if "readme" not in lower_folder:
        first_checks.append("Verify README exists and contains startup instructions.")
    first_checks.append("Open the project locally and run the likely startup command.")
    first_checks.append("Review any environment variable definitions before deploying.")

    team_questions.append("What is the expected deployment environment?")
    team_questions.append("Are there any required runtime environment variables?")
    if dockerfile.strip():
        team_questions.append("Is the Dockerfile the primary deployment path?")
    if "actions" in lower_cicd or "github" in lower_cicd:
        team_questions.append("Which GitHub workflow is the main CI/CD pipeline?")

    summary = (
        f"{data.get('project_name', 'Project')} onboarding summary with detected stack: "
        + ", ".join(detected)
    )

    return {
        "project_summary": summary,
        "detected_stack": ", ".join(detected),
        "important_files": ", ".join(important_files) or "No key files identified.",
        "likely_run_commands": ", ".join(likely_commands) or "No clear run commands were detected.",
        "dependency_notes": " ".join(dependency_notes),
        "environment_notes": " ".join(environment_notes),
        "docker_notes": " ".join(docker_notes),
        "cicd_notes": " ".join(cicd_notes),
        "risks": " ".join(risks) or "No immediate risks identified.",
        "missing_info": " ".join(missing_info) or "No missing project information identified.",
        "first_checks": " ".join(first_checks),
        "team_questions": " ".join(team_questions),
    }


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    conn = get_db_connection()
    if query:
        like_query = f"%{query}%"
        analyses = conn.execute(
            "SELECT * FROM analyses WHERE project_name LIKE ? OR project_summary LIKE ? ORDER BY created_at DESC",
            (like_query, like_query),
        ).fetchall()
    else:
        analyses = conn.execute("SELECT * FROM analyses ORDER BY created_at DESC").fetchall()
    conn.close()
    return render_template("index.html", analyses=analyses, query=query)


@app.route("/new", methods=["GET", "POST"])
def new_analysis():
    if request.method == "POST":
        data = {
            "project_name": request.form.get("project_name", "Untitled Project").strip(),
            "readme_text": request.form.get("readme_text", ""),
            "requirements_text": request.form.get("requirements_text", ""),
            "package_json_text": request.form.get("package_json_text", ""),
            "dockerfile_text": request.form.get("dockerfile_text", ""),
            "compose_text": request.form.get("compose_text", ""),
            "cicd_text": request.form.get("cicd_text", ""),
            "folder_tree_text": request.form.get("folder_tree_text", ""),
            "handoff_notes": request.form.get("handoff_notes", ""),
            "personal_notes": request.form.get("personal_notes", ""),
        }
        results = analyze_project(data)
        now = datetime.datetime.utcnow().isoformat()
        conn = get_db_connection()
        cursor = conn.execute(
            """
            INSERT INTO analyses (
                project_name,
                readme_text,
                requirements_text,
                package_json_text,
                dockerfile_text,
                compose_text,
                cicd_text,
                folder_tree_text,
                handoff_notes,
                project_summary,
                detected_stack,
                important_files,
                likely_run_commands,
                dependency_notes,
                environment_notes,
                docker_notes,
                cicd_notes,
                risks,
                missing_info,
                first_checks,
                team_questions,
                personal_notes,
                created_at,
                updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["project_name"],
                data["readme_text"],
                data["requirements_text"],
                data["package_json_text"],
                data["dockerfile_text"],
                data["compose_text"],
                data["cicd_text"],
                data["folder_tree_text"],
                data["handoff_notes"],
                results["project_summary"],
                results["detected_stack"],
                results["important_files"],
                results["likely_run_commands"],
                results["dependency_notes"],
                results["environment_notes"],
                results["docker_notes"],
                results["cicd_notes"],
                results["risks"],
                results["missing_info"],
                results["first_checks"],
                results["team_questions"],
                data["personal_notes"],
                now,
                now,
            ),
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return redirect(url_for("analysis_detail", analysis_id=new_id))

    return render_template("new_analysis.html")


@app.route("/analysis/<int:analysis_id>")
def analysis_detail(analysis_id):
    conn = get_db_connection()
    analysis = conn.execute(
        "SELECT * FROM analyses WHERE id = ?", (analysis_id,)
    ).fetchone()
    conn.close()
    if not analysis:
        return redirect(url_for("index"))
    return render_template("analysis_detail.html", analysis=analysis)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
