from django import forms
from .models import *

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ['name']

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ('name', 'biografia', 'country')

class Book_authorForm(forms.ModelForm):
    class Meta:
        model = Books_authors
        fields = ('book', 'author')

class Zhan_form(forms.ModelForm):
    class Meta:
        model = Zhanr
        fields = ['name']

class Type_book_form(forms.ModelForm):
    class Meta:
        model = Book_type
        fields = ['name']

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ('isbn', 'name', 'zhanr', 'year_izdanie', 'description', 'oblozka', 'type_book')

class Status_chtenia_form(forms.ModelForm):
    class Meta:
        model = Status_chtenia
        fields = ['name_status']

class Userr_form(forms.ModelForm):
    class Meta:
        model = Userr
        fields = ('name', 'email', 'data_rozdenia')

class PolkaForm(forms.ModelForm):
    class Meta:
        model = Polka
        fields = ('status', 'books', 'user')

class Uchastnik_club_form(forms.ModelForm):
    class Meta:
        model = Uchastnik_club
        fields = ('userr', 'book_club', 'data_vstuplenia')

class Book_club_form(forms.ModelForm):
    class Meta:
        model = Book_club
        fields = ('userr', 'name_club', 'decription', 'them_club')

class ObsuzdenieForm(forms.ModelForm):
    class Meta:
        model = Obsuzdenie
        fields = ('book', 'book_club', 'them_obsuzdenia', 'data_create')

class Message_in_discussion(forms.ModelForm):
    class Meta:
        model = message_in_obsuzdenie
        fields = ('userr', 'obsuzdenie', 'text_message', 'data_send')

class Recenze_form(forms.ModelForm):
    class Meta:
        model = Recenzia
        fields = ('book', 'userr', 'ocenka', 'text_recenze', 'data_ocenki')

class Status_subscribe_form(forms.ModelForm):
    class Meta:
        model = Status_podpiski
        fields = ['name']

class Subscribe_form(forms.ModelForm):
    class Meta:
        model = Subscribe
        fields = ('userr', 'status', 'data_nachala_deistvia_subscribe', 'data_okonchania_deistvia_subscribe', 'summa_oplata', 'data_oplata')