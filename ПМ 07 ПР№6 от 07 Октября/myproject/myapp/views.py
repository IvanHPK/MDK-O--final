from django.db.models import Q
from django.shortcuts import render
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from .models import *
from .forms import *


@login_required(login_url='login')
def home(request):
    return render(request, 'myproject/home.html')


@login_required(login_url='login')
def country(request):
    countries = Country.objects.all()
    search = request.GET.get('search', '')

    if search:
        countries = countries.filter(name__icontains=search)

    context = {'countries': countries, 'search': search}
    return render(request, 'myproject/country.html', context)


@login_required(login_url='login')
def author(request):
    authors = Author.objects.all()
    search = request.GET.get('search', '')

    if search:
        authors = authors.filter(name__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        authors = authors.filter(country_id=filter)
        filter = int(filter)

    countries = Country.objects.all()

    context = {
        'authors': authors,
        'countries': countries,
        'search': search,
        'filter': filter
    }
    return render(request, 'myproject/author.html', context)


@login_required(login_url='login')
def books_authors(request):
    books_authors = Books_authors.objects.all()
    search = request.GET.get('search', '')

    if search:
        books_authors = books_authors.filter(
            Q(book__name__icontains=search) |
            Q(author__name__icontains=search)
        )

    context = {
        'books_authors': books_authors,
        'search': search
    }
    return render(request, 'myproject/books_authors.html', context)


@login_required(login_url='login')
def zhanr(request):
    zhanrs = Zhanr.objects.all()
    search = request.GET.get('search', '')

    if search:
        zhanrs = zhanrs.filter(name__icontains=search)

    context = {'zhanrs': zhanrs, 'search': search}
    return render(request, 'myproject/zhanr.html', context)


@login_required(login_url='login')
def type_book(request):
    type_books = Book_type.objects.all()
    search = request.GET.get('search', '')

    if search:
        type_books = type_books.filter(name__icontains=search)

    context = {'type_books': type_books, 'search': search}
    return render(request, 'myproject/type_books.html', context)


@login_required(login_url='login')
def book(request):
    books = Book.objects.all()
    search = request.GET.get('search', '')

    if search:
        books = books.filter(name__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        books = books.filter(zhanr_id=filter)
        filter = int(filter)

    zhanrs = Zhanr.objects.all()

    context = {
        'books': books,
        'search': search,
        'filter': filter,
        'zhanrs': zhanrs
    }
    return render(request, 'myproject/book.html', context)


@login_required(login_url='login')
def status_chtenia(request):
    status_chtenias = Status_chtenia.objects.all()
    search = request.GET.get('search', '')

    if search:
        status_chtenias = status_chtenias.filter(name_status__icontains=search)

    context = {'status_chtenias': status_chtenias, 'search': search}
    return render(request, 'myproject/status_chtenia.html', context)


@login_required(login_url='login')
def userr(request):
    userrs = Userr.objects.all()
    search = request.GET.get('search', '')

    if search:
        userrs = userrs.filter(name__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        userrs = userrs.filter(email__icontains=filter)

    context = {'userrs': userrs, 'search': search, 'filter': filter}
    return render(request, 'myproject/userr.html', context)


@login_required(login_url='login')
def status_subscribe(request):
    status_subscribes = Status_podpiski.objects.all()
    search = request.GET.get('search', '')

    if search:
        status_subscribes = status_subscribes.filter(name__icontains=search)

    context = {'status_subscribes': status_subscribes, 'search': search}
    return render(request, 'myproject/status_subscribe.html', context)


@login_required(login_url='login')
def subscribe(request):
    subscribes = Subscribe.objects.all()
    search = request.GET.get('search', '')

    if search:
        subscribes = subscribes.filter(userr__name__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        subscribes = subscribes.filter(userr_id=filter)
        filter = int(filter)

    userrs = Userr.objects.all()

    context = {
        'subscribes': subscribes,
        'search': search,
        'filter': filter,
        'userrs': userrs
    }
    return render(request, 'myproject/subscribe.html', context)


@login_required(login_url='login')
def polka(request):
    polkas = Polka.objects.all()
    filter = request.GET.get('filter', '')

    if filter:
        polkas = polkas.filter(status_id=filter)
        filter = int(filter)

    statuses = Status_chtenia.objects.all()

    context = {
        'polkas': polkas,
        'filter': filter,
        'statuses': statuses
    }
    return render(request, 'myproject/polka.html', context)


@login_required(login_url='login')
def recenzia(request):
    recenzias = Recenzia.objects.all()
    search = request.GET.get('search', '')

    if search:
        recenzias = recenzias.filter(text_recenze__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        recenzias = recenzias.filter(userr_id=filter)
        filter = int(filter)

    userrs = Userr.objects.all()

    context = {
        'recenzias': recenzias,
        'search': search,
        'filter': filter,
        'userrs': userrs
    }
    return render(request, 'myproject/recenzia.html', context)


@login_required(login_url='login')
def uchastnik_club(request):
    uchastniks = Uchastnik_club.objects.all()
    filter = request.GET.get('filter', '')

    if filter:
        uchastniks = uchastniks.filter(userr_id=filter)
        filter = int(filter)

    userrs = Userr.objects.all()

    context = {
        'uchastniks': uchastniks,
        'filter': filter,
        'userrs': userrs
    }
    return render(request, 'myproject/uchastnik.html', context)


@login_required(login_url='login')
def book_club(request):
    book_clubs = Book_club.objects.all()
    search = request.GET.get('search', '')

    if search:
        book_clubs = book_clubs.filter(name_club__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        book_clubs = book_clubs.filter(userr_id=filter)
        filter = int(filter)

    userrs = Userr.objects.all()

    context = {
        'book_clubs': book_clubs,
        'search': search,
        'filter': filter,
        'userrs': userrs
    }
    return render(request, 'myproject/book_club.html', context)


@login_required(login_url='login')
def obsuzdenie(request):
    obsuzdenies = Obsuzdenie.objects.all()
    search = request.GET.get('search', '')

    if search:
        obsuzdenies = obsuzdenies.filter(them_obsuzdenia__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        obsuzdenies = obsuzdenies.filter(book_club_id=filter)
        filter = int(filter)

    book_clubs = Book_club.objects.all()

    context = {
        'obsuzdenies': obsuzdenies,
        'search': search,
        'filter': filter,
        'book_clubs': book_clubs
    }
    return render(request, 'myproject/obsuzdenia.html', context)


@login_required(login_url='login')
def obsuzdenie_in_messages(request):
    messages = message_in_obsuzdenie.objects.all()
    search = request.GET.get('search', '')

    if search:
        messages = messages.filter(text_message__icontains=search)

    filter = request.GET.get('filter', '')
    if filter:
        messages = messages.filter(userr_id=filter)
        filter = int(filter)

    userrs = Userr.objects.all()

    context = {
        'messages': messages,
        'search': search,
        'filter': filter,
        'userrs': userrs
    }
    return render(request, 'myproject/messages.html', context)


class RecordAccess(LoginRequiredMixin, PermissionRequiredMixin):
    login_url = 'login'

    def get_permission_required(self):
        return ['myapp.' + self.action + '_' + self.model.__name__.lower()]


class AddRecord(RecordAccess, CreateView):
    action = 'add'
    template_name = 'myproject/add.html'


class EditRecord(RecordAccess, UpdateView):
    action = 'change'
    template_name = 'myproject/edit.html'


class DeleteRecord(RecordAccess, DeleteView):
    action = 'delete'
    template_name = 'myproject/delete.html'