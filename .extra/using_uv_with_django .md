# Using `uv` with a Django Project

To use `uv` in a Django project, install `uv` globally on your system, initialize your project folder with `uv init`, and install Django using `uv add django`. `uv` automatically manages your Python version, creates a `.venv` virtual environment, and tracks dependencies in `pyproject.toml` and `uv.lock`.

## 1. Install `uv` on Your System

Follow the [Astral `uv` installation guide](https://docs.astral.sh/uv/getting-started/installation/) to install the standalone binary:

### macOS / Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 2. Set Up a Brand New Django Project

Use the `--no-package` flag when initializing so `uv` keeps a flat directory layout that matches what Django expects.

```bash
# 1. Create and enter your project directory
mkdir myproject && cd myproject

# 2. Initialize uv with a pinned Python version (uv downloads Python if missing)
uv init --no-package --python 3.13

# 3. Remove the default placeholder script
rm main.py

# 4. Install Django (creates .venv, pyproject.toml, and uv.lock)
uv add django

# 5. Scaffold the Django project in the current directory
uv run django-admin startproject config .
```

## 3. Add `uv` to an Existing Django Project

If you already have a Django codebase using `requirements.txt` and `pip`, run these commands in your project root:

```bash
# 1. Initialize uv in the existing folder
uv init --no-package

# 2. Import existing dependencies from requirements.txt
uv add -r requirements.txt

# 3. Optional: Import dev tools separately
uv add --dev -r requirements-dev.txt
```

## 4. Daily Django Commands with `uv`

Instead of manually activating `.venv` every time, prefix standard Django commands with `uv run`:

| Task | Command |
| :--- | :--- |
| **Start development server** | `uv run python manage.py runserver` |
| **Create a new app** | `uv run python manage.py startapp blog` |
| **Run migrations** | `uv run python manage.py migrate` |
| **Add a package** | `uv add djangorestframework` |
| **Add dev tools** | `uv add --dev pytest ruff` |
| **Sync environment** | `uv sync` *(installs exact versions from `uv.lock` on another machine)* |

> **Git Best Practice:** Commit `pyproject.toml`, `uv.lock`, and `.python-version` to Git, while keeping `.venv/` in your `.gitignore`.

## 5. Essential Django Commands Cheat Sheet

Here is a complete reference of common Django commands using `uv run` so you don't need to manually activate `.venv`.

### Project & App Setup

| Task | Command |
| :--- | :--- |
| Create a new Django project (in current folder) | `uv run django-admin startproject config .` |
| Create a new Django app | `uv run python manage.py startapp blog` |
| Run the development server | `uv run python manage.py runserver` |
| Run server on a specific port | `uv run python manage.py runserver 8080` |
| Check project for common issues | `uv run python manage.py check` |

### Database & Migrations

| Task | Command |
| :--- | :--- |
| Create migration files from `models.py` changes | `uv run python manage.py makemigrations` |
| Create migrations for a specific app | `uv run python manage.py makemigrations blog` |
| Apply all pending migrations | `uv run python manage.py migrate` |
| Show status of all migrations | `uv run python manage.py showmigrations` |
| View the raw SQL for a specific migration | `uv run python manage.py sqlmigrate blog 0001` |
| Roll back migrations for an app to a specific step | `uv run python manage.py migrate blog 0001` |

### Users & Admin Panel

| Task | Command |
| :--- | :--- |
| Create an admin superuser | `uv run python manage.py createsuperuser` |
| Change a user's password | `uv run python manage.py changepassword <username>` |

### Shell, Testing & Debugging

| Task | Command |
| :--- | :--- |
| Open the interactive Django Python shell | `uv run python manage.py shell` |
| Open the database CLI shell (`dbshell`) | `uv run python manage.py dbshell` |
| Run all tests | `uv run python manage.py test` |
| Run tests for a specific app | `uv run python manage.py test blog` |
| Inspect an existing database to generate models | `uv run python manage.py inspectdb` |

### Static Files & Data Backup

| Task | Command |
| :--- | :--- |
| Collect static files for production | `uv run python manage.py collectstatic` |
| Export database data to a JSON file | `uv run python manage.py dumpdata --indent 2 > data.json` |
| Load data from a JSON file into the database | `uv run python manage.py loaddata data.json` |
| Clear expired user sessions from the database | `uv run python manage.py clearsessions` |