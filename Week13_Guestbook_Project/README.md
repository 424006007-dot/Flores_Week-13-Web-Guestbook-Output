# Web Guestbook - NTC_PC15 Week 13

Django ModelForm guestbook with CSRF protection and server-side validation.

## Run
    pip install django
    python manage.py migrate
    python manage.py runserver
Open http://127.0.0.1:8000/  (Admin: /admin/ - user `admin`, password `LabAdmin#2026`)

## Test
    python manage.py test      # 6 tests

## Key files
- guestbook/models.py  - Entry (name, message, created_at)
- guestbook/forms.py   - EntryForm (ModelForm)
- guestbook/views.py   - guestbook() branches on request.method, is_valid() before save()
- guestbook/templates/guestbook.html - {% csrf_token %} inside the POST form
