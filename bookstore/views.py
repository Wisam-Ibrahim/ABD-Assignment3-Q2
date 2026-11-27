from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect

from .forms import BookForm
from .models import Book


def book_list(request):
    """/books/ - list all books in the bookstore."""
    books = Book.objects.all()
    return render(request, 'bookstore/book_list.html', {'books': books})


def book_detail(request, book_id):
    """/book/<int:book_id>/ - details of one book."""
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'bookstore/book_detail.html', {'book': book})


def book_update(request, book_id):
    """/book/<int:book_id>/update/ - edit a book's details."""
    book = get_object_or_404(Book, pk=book_id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{book.title}" was updated.')
            return redirect('bookstore:book_detail', book_id=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'bookstore/book_form.html', {'form': form, 'book': book})


def book_delete(request, book_id):
    """/book/<int:book_id>/delete/ - delete a book (confirmation, then POST)."""
    book = get_object_or_404(Book, pk=book_id)
    if request.method == 'POST':
        title = book.title
        book.delete()
        messages.success(request, f'"{title}" was deleted.')
        return redirect('bookstore:book_list')
    return render(request, 'bookstore/book_confirm_delete.html', {'book': book})
