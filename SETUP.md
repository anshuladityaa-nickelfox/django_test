# test2

AI-Generated Django Project with Advanced Features

## Features Included

mail, notification, rbac, upload, error_handling, logging

## Setup Instructions

### 1. Setup Git Hooks (IMPORTANT - Do this first!)

After cloning the repository, you MUST configure git hooks to enable quality gates:

**Windows:**
```bash
setup-hooks.bat
```

**macOS/Linux:**
```bash
chmod +x setup-hooks.sh
./setup-hooks.sh
```

Or manually:
```bash
git config core.hooksPath .githooks
```

This enables pre-commit and pre-push quality gates that ensure code quality.

### 2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Unix/Mac
   ```

### 3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 4. Configure environment variables:
   Create a `.env` file in the project root with necessary configurations.

### 5. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

### 6. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

### 7. Run development server:
   ```bash
   python manage.py runserver
   ```

## Feature-Specific Setup


## mail_service
mail_service generated
## notifications
notifications generated
## rbac
rbac generated
## uploads
uploads generated
## error_handler
error_handler generated
## logging_system
logging_system generated

## Additional Settings

Add the following to your settings.py if needed:



## Production Checklist

- [ ] Change SECRET_KEY in settings.py
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Set up proper database (PostgreSQL recommended)
- [ ] Configure email backend
- [ ] Set up static file serving
- [ ] Configure logging
- [ ] Set up SSL/TLS
- [ ] Configure CORS if needed
- [ ] Set up monitoring and error tracking

## API Documentation

Access the API at: http://localhost:8000/api/

Admin panel: http://localhost:8000/admin/

## Support

For issues or questions, refer to the Django documentation: https://docs.djangoproject.com/
