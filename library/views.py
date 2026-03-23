from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth import login
from .models import Book, Borrow
from django.contrib.auth.decorators import login_required
from datetime import date

def register(request):
    if request.method == 'POST':
        form=RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('book_list')
    else:
        form=RegisterForm()
    return render(request,"register.html",{'form':form})

def book_list(request):

    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    return render(request, 'books.html', {'books': books})


@login_required
def borrow_book(request, book_id):

    book = Book.objects.get(id=book_id)

    if book.available > 0:

        Borrow.objects.create(
            user=request.user,
            book=book
        )

        book.available -= 1
        book.save()

    return redirect('book_list')


@login_required
def return_book(request, borrow_id):

    borrow = Borrow.objects.get(id=borrow_id)

    borrow.return_date = date.today()
    borrow.save()

    book = borrow.book
    book.available += 1
    book.save()

    return redirect('my_books')


@login_required
def my_books(request):

    borrowed = Borrow.objects.filter(user=request.user, return_date=None)

    return render(request, 'my_books.html', {'borrowed': borrowed})