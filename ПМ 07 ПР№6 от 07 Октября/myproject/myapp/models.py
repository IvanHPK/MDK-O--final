from django.db import models


class Country(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=20)
    biografia = models.TextField()
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    def __str__(self):
        return self.name


class Zhanr(models.Model):
    name = models.CharField(max_length=30)
    def __str__(self):
        return self.name


class Book_type(models.Model):
    name = models.CharField(max_length=20)
    def __str__(self):
        return self.name


class Book(models.Model):
    isbn = models.CharField(max_length=20)
    name = models.CharField(max_length=40)
    zhanr = models.ForeignKey(Zhanr, on_delete=models.CASCADE)
    year_izdanie = models.DateField()
    description = models.TextField()
    oblozka = models.TextField()
    type_book = models.ForeignKey(Book_type, on_delete=models.CASCADE)
    def __str__(self):
        return self.name


class Books_authors(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    def __str__(self):
        return self.book.name + " — " + self.author.name


class Status_chtenia(models.Model):
    name_status = models.CharField(max_length=20)
    def __str__(self):
        return self.name_status


class Status_podpiski(models.Model):
    name = models.CharField(max_length=20)
    def __str__(self):
        return self.name


class Userr(models.Model):
    name = models.CharField(max_length=20)
    email = models.CharField(max_length=30)
    data_rozdenia = models.DateField()
    def __str__(self):
        return self.name


class Subscribe(models.Model):
    userr = models.ForeignKey(Userr, on_delete=models.CASCADE)
    status = models.ForeignKey(Status_podpiski, on_delete=models.CASCADE)
    data_nachala_deistvia_subscribe = models.DateField()
    data_okonchania_deistvia_subscribe = models.DateField()
    summa_oplata = models.DecimalField(max_digits=10, decimal_places=3)
    data_oplata = models.DateField()
    def __str__(self):
        return self.userr.name


class Polka(models.Model):
    status = models.ForeignKey(Status_chtenia, on_delete=models.CASCADE)
    books = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(Userr, on_delete=models.CASCADE)
    def __str__(self):
        return self.books.name


class Recenzia(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    userr = models.ForeignKey(Userr, on_delete=models.CASCADE)
    ocenka = models.IntegerField()
    text_recenze = models.TextField()
    data_ocenki = models.DateField()
    def __str__(self):
        return self.book.name


class Book_club(models.Model):
    userr = models.ForeignKey(Userr, on_delete=models.CASCADE)
    name_club = models.CharField(max_length=20)
    decription = models.TextField()
    them_club = models.CharField(max_length=20)
    def __str__(self):
        return self.name_club


class Uchastnik_club(models.Model):
    userr = models.ForeignKey(Userr, on_delete=models.CASCADE)
    book_club = models.ForeignKey(Book_club, on_delete=models.CASCADE)
    data_vstuplenia = models.DateField()
    def __str__(self):
        return self.userr.name + " — " + self.book_club.name_club


class Obsuzdenie(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    book_club = models.ForeignKey(Book_club, on_delete=models.CASCADE)
    them_obsuzdenia = models.CharField(max_length=100)
    data_create = models.DateField()
    def __str__(self):
        return self.them_obsuzdenia


class message_in_obsuzdenie(models.Model):
    userr = models.ForeignKey(Userr, on_delete=models.CASCADE)
    obsuzdenie = models.ForeignKey(Obsuzdenie, on_delete=models.CASCADE)
    text_message = models.TextField()
    data_send = models.DateField()
    def __str__(self):
        return self.obsuzdenie.them_obsuzdenia