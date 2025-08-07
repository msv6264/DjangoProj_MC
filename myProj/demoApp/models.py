from django.db import models

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pubDate = models.DateTimeField("date published")

    # Question => table name
    # pubDate and question_text => col names

class studentInfo(models.Model):
    studentName = models.CharField(max_length=200)
    studentMobileNo = models.CharField(max_length=10)
    studentBranchName = models.CharField(max_length=100)
    studentCollegeName = models.CharField(max_length=200)