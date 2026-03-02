# test2
## Description
A Django project for testing purposes.

## Setup
1. **Create a virtual environment**: `python -m venv venv`
2. **Activate the virtual environment**: 
   - On Windows: `venv\Scripts\activate`
   - On Unix/Linux/MacOS: `source venv/bin/activate`
3. **Install dependencies**: `pip install django`
4. **Navigate to the project directory**: `cd test2`
5. **Migrate the database**: `python manage.py migrate`
6. **Run the development server**: `python manage.py runserver`

## Structure
```markdown
test2/
    manage.py
    test2/
        __init__.py
        asgi.py
        settings.py
        urls.py
        wsgi.py
    venv/
```

## Features
* Basic Django project structure
* Virtual environment setup
* Database migration
* Development server setup
