from django.db import models

class Bookstore(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    published_date = models.DateField()

    class Meta:
        db_table = 'testapp'   # table name

    def __str__(self):
        return self.title
