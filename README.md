# Django REST Framework API

This repository contains a Django REST Framework API project.

## Overview

- Django app code is located in the `server/` directory.
- SQLite database: `db.sqlite3` (ignored by `.gitignore`).
- Uploaded user assets are stored under `Assets/user_photos/` and `Assets/user_proof/` and are intentionally git-ignored.

## Prerequisites (Windows, cmd.exe)

- Python 3.8+ installed and available on PATH
- Optional: Git

## Setup (Windows cmd)

Open `cmd.exe` in the project root and run:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you don't have `requirements.txt` up-to-date, install Django and DRF manually:

```cmd
pip install django djangorestframework
```

## Database migrations

```cmd
python manage.py makemigrations
python manage.py migrate
```

## Create superuser (optional)

```cmd
python manage.py createsuperuser
```

## Run development server

```cmd
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` in your browser.

## Notes

- The `.gitignore` already excludes virtual environment folders, editor files, `db.sqlite3`, and the `Assets/user_photos` and `Assets/user_proof` upload folders. If you accidentally committed large or sensitive files, remove them from the repo history carefully.

- To remove already tracked files that should be ignored, run:

```cmd
git rm -r --cached Assets/user_photos Assets/user_proof
git commit -m "Remove uploaded assets from tracking"
```

Use this repo as a starting point for building or extending the API.
