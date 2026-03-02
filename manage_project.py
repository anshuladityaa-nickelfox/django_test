#!/usr/bin/env python3
"""
Cross-platform project management script for test2
Works on Windows, macOS, and Linux
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

PROJECT_NAME = "test2"
VENV_DIR = "venv"
REQUIREMENTS_FILE = "requirements.txt"


def get_python_cmd():
    """Get the appropriate Python command for the platform"""
    return "python" if platform.system() == "Windows" else "python3"


def get_venv_activate():
    """Get the virtual environment activation command"""
    if platform.system() == "Windows":
        return os.path.join(VENV_DIR, "Scripts", "activate.bat")
    return os.path.join(VENV_DIR, "bin", "activate")


def get_venv_python():
    """Get the Python executable in the virtual environment"""
    if platform.system() == "Windows":
        return os.path.join(VENV_DIR, "Scripts", "python.exe")
    return os.path.join(VENV_DIR, "bin", "python")


def run_command(cmd, shell=True):
    """Run a command and handle errors"""
    try:
        result = subprocess.run(cmd, shell=shell, check=True, text=True)
        return result.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"Error: Command failed with exit code {e.returncode}")
        return False


def setup():
    """Full setup: venv, dependencies, migrations, superuser"""
    print("=" * 50)
    print(f"Setting up {PROJECT_NAME}")
    print("=" * 50)

    # Create virtual environment
    if not os.path.exists(VENV_DIR):
        print("\nCreating virtual environment...")
        python_cmd = get_python_cmd()
        if not run_command(f"{python_cmd} -m venv {VENV_DIR}"):
            print("Failed to create virtual environment")
            return False

    # Install dependencies
    print("\nInstalling dependencies...")
    venv_python = get_venv_python()
    if not run_command(f"{venv_python} -m pip install --upgrade pip"):
        print("Failed to upgrade pip")
        return False
    if not run_command(f"{venv_python} -m pip install -r {REQUIREMENTS_FILE}"):
        print("Failed to install dependencies")
        return False

    # Create .env file
    print("\nSetting up environment file...")
    if not os.path.exists(".env"):
        if os.path.exists(".env.example"):
            import shutil

            shutil.copy(".env.example", ".env")
            print("Created .env file from .env.example")
            print("Please edit .env file with your configuration")

    # Run migrations
    print("\nRunning migrations...")
    if not run_command(f"{venv_python} manage.py makemigrations"):
        print("Warning: makemigrations had issues")
    if not run_command(f"{venv_python} manage.py migrate"):
        print("Failed to run migrations")
        return False

    # Create superuser
    print("\nCreating superuser...")
    print("Please create an admin account:")
    run_command(f"{venv_python} manage.py createsuperuser")

    # Collect static files
    print("\nCollecting static files...")
    run_command(f"{venv_python} manage.py collectstatic --noinput")

    print("\n" + "=" * 50)
    print("Setup complete!")
    print("=" * 50)
    print(f"\nTo start the server, run: {get_python_cmd()} manage.py runserver")
    return True


def quickstart():
    """Quick start: minimal setup and run server"""
    print(f"Quick starting {PROJECT_NAME}...")

    # Create venv if needed
    if not os.path.exists(VENV_DIR):
        print("Creating virtual environment...")
        python_cmd = get_python_cmd()
        run_command(f"{python_cmd} -m venv {VENV_DIR}")

    venv_python = get_venv_python()

    # Install dependencies if needed
    django_installed = os.path.exists(os.path.join(VENV_DIR, "lib")) or os.path.exists(
        os.path.join(VENV_DIR, "Lib")
    )
    if not django_installed:
        print("Installing dependencies...")
        run_command(f"{venv_python} -m pip install -r {REQUIREMENTS_FILE}")

    # Create .env if needed
    if not os.path.exists(".env") and os.path.exists(".env.example"):
        import shutil

        shutil.copy(".env.example", ".env")

    # Run migrations if db doesn't exist
    if not os.path.exists("db.sqlite3"):
        print("Running migrations...")
        run_command(f"{venv_python} manage.py migrate")

    # Start server
    print("Starting server...")
    run_command(f"{venv_python} manage.py runserver")


def run():
    """Run the development server"""
    venv_python = get_venv_python()
    if not os.path.exists(venv_python):
        print("Virtual environment not found. Run setup first.")
        return False
    run_command(f"{venv_python} manage.py runserver")


def create_superuser():
    """Create a Django superuser"""
    print("Django Superuser Creation")
    print("=" * 50)
    print("This will create a Django superuser account.")
    print("You'll be prompted for username, email, and password.\n")

    venv_python = get_venv_python()
    if not os.path.exists(venv_python):
        print("Virtual environment not found. Run setup first.")
        return False

    run_command(f"{venv_python} manage.py createsuperuser")
    print("\nSuperuser created successfully!")
    print("You can now login to Django admin at: http://127.0.0.1:8000/admin/")


def show_help():
    """Show help message"""
    print(f"""
{PROJECT_NAME} Management Script
{"=" * 50}

Usage: {get_python_cmd()} manage_project.py [command]

Commands:
  setup         Full setup (venv, deps, migrations, superuser)
  quickstart    Quick start (minimal setup + run server)
  run           Run development server
  superuser     Create a superuser account
  help          Show this help message

Examples:
  {get_python_cmd()} manage_project.py setup
  {get_python_cmd()} manage_project.py run
""")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_help()
        sys.exit(0)

    command = sys.argv[1].lower()

    if command == "setup":
        setup()
    elif command == "quickstart":
        quickstart()
    elif command == "run":
        run()
    elif command == "superuser":
        create_superuser()
    elif command == "help":
        show_help()
    else:
        print(f"Unknown command: {command}")
        show_help()
        sys.exit(1)
