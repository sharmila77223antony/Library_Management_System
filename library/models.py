from django.db import models
from django.contrib.auth.models import User
from datetime import timedelta
from django.utils.timezone import now

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20)
    image = models.ImageField(upload_to='books/',null=True,blank=True)
    quantity = models.IntegerField()
    available = models.IntegerField()

    def __str__(self):
        return self.title

def get_due_date():
    return now().date() + timedelta(days=7)

class Borrow(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True,null=True,blank=True)
    due_date = models.DateField(default=get_due_date())
    return_date = models.DateField(null=True,blank=True)
    reminder_sent = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} borrowed {self.book.title}"
    
