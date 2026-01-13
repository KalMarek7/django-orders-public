# RecipeHub - Django Order Management System

An intelligent Order Management System designed for speed and accuracy, featuring AI-powered receipt scanning.

-   **Backend:** Django using `Generic Class-Based Views` for streamlined CRUD operations and maintainable logic.

-   **Authentication:** Integrated `Django Auth` for secure user sessions and `Django Admin` for robust data management.

-   **Frontend & Styling:** Tailwind CSS for a modern, responsive UI. Managed via the `django-tailwind` extension. Formatted and linted with `djlint` to ensure template consistency.

-   **AI OCR Integration:** Automated data extraction from receipt images using the `Gemini API`.

![Screenshot](./screenshot1.png "Screenshot of the app")

![Screenshot](./screenshot2.png "Screenshot of the app")

## How to run

### Environment Setup

This project uses a fallback system to minimize setup time. By default, it will attempt to read from a `.env` file; if missing, it defaults to non-production values from `.env.example` included in the repository.

#### Enabling AI Features

To use the Gemini-powered receipt processing, you need an API key:

1. Obtain a key from [Google AI Studio](https://aistudio.google.com/).
2. Create a file named `.env` in the project root.
3. Copy the contents of `.env.example` into `.env`.
4. Fill in the `GOOGLE_API_KEY` variable.

> **Note:** The app will still launch without a key, but the receipt upload feature will not function.

### Running the app

Using [uv](https://github.com/astral-sh/uv) on Linux:

```
git clone https://github.com/KalMarek7/django-orders-public.git
cd django-orders-public
uv sync
chmod +x ./build_db.sh
./build_db.sh
uv run manage.py runserver
```

Using venv and pip on Linux:

```
git clone https://github.com/KalMarek7/django-orders-public.git
cd django-orders-public
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
chmod +x ./build_db.sh
./build_db.sh
python3 manage.py runserver
```
