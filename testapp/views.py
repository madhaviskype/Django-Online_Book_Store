from django.shortcuts import render, redirect, get_object_or_404
from .models import Bookstore

# READ
def book_list(request):
    books = Bookstore.objects.all()
    return render(request, 'index.html', {'book_list': books})

# CREATE
def add_book(request):
    if request.method == 'POST':
        Bookstore.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            published_date=request.POST['published_date']
        )
        return redirect('/')
    return redirect('/')

# UPDATE
def edit_book(request, id):
    book = get_object_or_404(Bookstore, id=id)
    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.published_date = request.POST['published_date']
        book.save()
        return redirect('/')
    return render(request, 'edit.html', {'book': book})

# DELETE
def delete_book(request, id):
    book = get_object_or_404(Bookstore, id=id)
    book.delete()
    return redirect('/')
