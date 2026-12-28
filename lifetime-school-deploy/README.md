# LIFETIME English School — Django website

A responsive, presentation-ready starter website for LIFETIME o‘quv markazi.

## Included
- Uzbek-language public website
- Home, About, Courses, Teachers, Gallery, Contact pages
- Online application form stored in the database
- Django admin for courses, teachers, gallery items, testimonials and applications
- Responsive layout and mobile navigation
- SEO basics, sitemap and robots.txt
- SQLite for local development; PostgreSQL supported through environment variables

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and admin at http://127.0.0.1:8000/admin/.

## Important before public launch
Replace demo teacher names, sample testimonials, address and gallery placeholders with verified information and real photos. The published student count and phone number are supplied by the center and should be reconfirmed. Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and `DJANGO_ALLOWED_HOSTS` in production. Configure PostgreSQL and HTTPS.

## Admin
Create content through `/admin/`. Courses and teachers appear automatically on the public pages. Applications are saved in the admin panel.
