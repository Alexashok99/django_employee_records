# Django Employee Records

A Django application for managing and displaying employee records. The project
uses SQLite for local development and includes a basic employee directory page.

## Features

- Employee and department models
- Employee manager relationships
- Django admin interface
- Employee directory displayed in an HTML table
- SQLite database for local development

## Development Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`

## Setup

Clone the repository and enter the project directory:

```powershell
git clone https://github.com/Alexashok99/django_employee_records.git
cd django_employee_records
```

### Option 1: Use uv

Create the environment and install dependencies:

```powershell
uv sync
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Option 2: Use pip

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install Django:

```powershell
python -m pip install --upgrade pip
python -m pip install django
```

## Database Setup

Apply the Django migrations:

```powershell
python manage.py migrate
```

## Running the Development Server

```powershell
python manage.py runserver
```

Open <http://127.0.0.1:8000/> to view the employee directory.

The Django admin is available at <http://127.0.0.1:8000/admin/>.

## Django Admin

Create a local administrator account:

```powershell
python manage.py createsuperuser
```

Then open the admin page and sign in with the account credentials.

## Tests

Run the Django test suite:

```powershell
python manage.py test
```

## Project Structure

- `employees/` - Employee and department models
- `employees_main/` - Django project settings and home view
- `templates/` - HTML templates
- `employees_main/static/` - Static CSS and JavaScript files
- `db.sqlite3` - Local SQLite database
- `pyproject.toml` - Project dependencies and Python version

## Useful Commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py shell
python manage.py collectstatic
python manage.py test
```