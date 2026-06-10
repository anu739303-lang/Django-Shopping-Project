# Flipkart (Django demo)

## Project Overview

Flipkart is a small Django-based e-commerce demo contained in this repository. It includes two Django apps: `clothing` (product/catalog management) and `shopping` (shopping cart / ordering flows). The project uses SQLite for local development and follows standard Django project structure.

## Features

- Product catalog and basic product models (in `clothing`)
- Shopping/cart and ordering basics (in `shopping`)
- Admin site configuration for managing data

## Prerequisites

- Python 3.10+ (or a compatible Python 3.x)
- pip
- Optional: a virtual environment tool (venv, virtualenv)

## Setup (Windows PowerShell)

1. Activate the project's virtual environment (if present). Example (this repository contains a virtualenv named ``):

```powershell
& .\\Scripts\\Activate.ps1
```

2. Install dependencies (if you have a `requirements.txt`):

```powershell
pip install -r requirements.txt
# Or install Django if no requirements file exists
pip install django
```

3. Apply database migrations:

```powershell
python manage.py migrate
```

4. (Optional) Create a superuser for the admin site:

```powershell
python manage.py createsuperuser
```

5. Run the development server:

```powershell
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Running Tests

```powershell
python manage.py test
```

## Project Structure (key files)

- [manage.py](manage.py) — Django management script
- [flipkart/](flipkart/) — Django project package (settings, urls, wsgi/asgi)
- [flipkart/settings.py](flipkart/settings.py#L1) — project settings
- [flipkart/urls.py](flipkart/urls.py#L1) — URL configuration
- [clothing/](clothing/) — `clothing` app (models, views, admin)
- [shopping/](shopping/) — `shopping` app (cart, orders)
- [db.sqlite3](db.sqlite3) — local SQLite database (used for development)

Note: When referencing files above, paths are workspace-relative.

## Contributing

- Fork the repo, create a feature branch, and open a pull request.
- Add tests for new features and ensure existing tests pass.

## License

No license specified. Add a `LICENSE` file if you intend to open-source this project.

## Contact

If you need help or want improvements to this README, ask in the repository or open an issue.

## Author 
Anamika