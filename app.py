"""Food Ordering and Delivery System - launcher.

The application itself lives in backend/APP.py: it serves the
frontend (../frontend) as the site root and exposes the REST
API over the online MySQL `defaultdb` database. This file only
starts it, so `py app.py` from the project root opens the full app
at http://127.0.0.1:5000. It automatically uses the project's venv.

Database settings are loaded from `backend/.env` or the process
environment by `backend/config.py`.
"""

import os
import subprocess
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
VENV_PYTHON = os.path.join(PROJECT_DIR, "venv", "Scripts", "python.exe")

# Keep `py app.py` on the Python environment that has the working DB setup.
if os.path.isfile(VENV_PYTHON):
    current_python = os.path.normcase(os.path.abspath(sys.executable))
    project_python = os.path.normcase(os.path.abspath(VENV_PYTHON))
    if current_python != project_python:
        result = subprocess.call(
            [project_python, os.path.abspath(__file__)] + sys.argv[1:]
        )
        raise SystemExit(result)

# Make backend/APP.py (and its config/db modules) importable.
BACKEND_DIR = os.path.join(PROJECT_DIR, "backend")
sys.path.insert(0, BACKEND_DIR)

from APP import app  # noqa: E402  (needs the backend dir on sys.path)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000,
            debug=os.environ.get("FLASK_DEBUG", "1") == "1")
