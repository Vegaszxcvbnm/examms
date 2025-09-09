from django.db import models

class StudenRecord(models.Model):
    student_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=100)
    Course = models.CharField(max_length=100)
    year_level = models.IntegerField()
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name