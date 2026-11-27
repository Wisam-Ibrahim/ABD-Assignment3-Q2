from django.test import TestCase
from django.urls import reverse
from .models import Book


class BookstoreTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(title='Dune', author='Frank Herbert', price='9.99')

    def test_list(self):
        r = self.client.get('/books/')
        self.assertContains(r, 'Dune')

    def test_detail(self):
        self.assertContains(self.client.get(f'/book/{self.book.id}/'), 'Frank Herbert')

    def test_detail_404(self):
        self.assertEqual(self.client.get('/book/999/').status_code, 404)

    def test_update(self):
        url = f'/book/{self.book.id}/update/'
        self.assertEqual(self.client.get(url).status_code, 200)
        r = self.client.post(url, {'title': 'Dune Messiah', 'author': 'Frank Herbert', 'price': '12.50'})
        self.assertRedirects(r, f'/book/{self.book.id}/')
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, 'Dune Messiah')

    def test_delete(self):
        url = f'/book/{self.book.id}/delete/'
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertRedirects(self.client.post(url), '/books/')
        self.assertFalse(Book.objects.filter(pk=self.book.id).exists())
