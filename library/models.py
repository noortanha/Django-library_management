from django.db import models
from accounts.models import Author,Member


class Category(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, null =True)

    def __str__(self):
        return self.name



class Books(models.Model):
    title = models.CharField(max_length=150)
    author = models.ManyToManyField(Author, related_name='books')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name= 'books')
    ISBN = models.CharField(max_length=20, unique=True)
    status = models.BooleanField(default=True)
    total_copies = models.PositiveBigIntegerField(default=0)

    def save (self, *args, **kwargs):
        if self.total_copies == 0:
            self.status = False
        else :
            self.status = True
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
    


class BorrowRecords(models.Model):
    book = models.ForeignKey(Books, on_delete=models.CASCADE, related_name='borrowed_books')
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='borrowed_by')
    borrow_date = models.DateTimeField(auto_now_add=True)
    return_date = models.DateTimeField(null=True, blank=True)
    returned = models.BooleanField(default=False)
    status = models.TextField(null=True, blank=True)
    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title}"

