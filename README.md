# ABD Assignment 03 - Question 2 (Bookstore)

Run (from inside this folder):
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser     # to add books from /admin/
    python manage.py runserver

Open:
    http://127.0.0.1:8000/books/
    http://127.0.0.1:8000/book/1/
    http://127.0.0.1:8000/book/1/update/
    http://127.0.0.1:8000/book/1/delete/

Add books first at http://127.0.0.1:8000/admin/ (section Books).
Tests: python manage.py test
