# Company Portfolio Website

A modern, production-ready company portfolio website built with Django, Bootstrap 5 and SQLite for local development.

## Features
- Responsive home, about, services, portfolio, blog, careers, contact and policy pages
- Clean reusable templates and static assets
- Authentication pages and admin-ready structure
- SEO-friendly base templates and custom error pages

## Setup
1. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations
   ```bash
   python manage.py migrate
   ```
4. Create a superuser
   ```bash
   python manage.py createsuperuser
   ```
5. Start the development server
   ```bash
   python manage.py runserver
   ```

## Testing
```bash
python manage.py test
```
