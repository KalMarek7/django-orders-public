#!/bin/bash
echo "Activating virtual environment..."
source ./.venv/bin/activate

echo "Running Django migrations to build/update the database schema..."
python3 manage.py migrate --noinput

echo "Seeding initial data..."
python3 seed_db.py

echo "Database built and migrated."

echo "Creating a Django superuser. Follow the prompts."
python3 manage.py createsuperuser