from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone


class Team(models.Model):
    id = models.AutoField(primary_key=True)
    teamName = models.CharField(max_length=100)

    def __str__(self):
        return self.teamName


class Person(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    tz = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.IntegerField()
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True)
    isAdmin = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# כאן מוגדרות רק האופציות לסטטוס
class StatusOptions(models.TextChoices):
    NEW = 'NEW', 'חדש'
    IN_PROGRESS = 'PROGRESS', 'בתהליך'
    COMPLETED = 'DONE', 'הושלם'


class Task(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    finalDate = models.DateField()
    person = models.ForeignKey(Person, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(
        max_length=10,
        choices=StatusOptions.choices,
        default=StatusOptions.NEW,
    )
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True, blank=True)

    # השורה temp_field הועברה לכאן - בתוך המודל Task
    temp_field = models.IntegerField(default=1)

    def clean(self):
        super().clean()
        if self.finalDate and self.finalDate < timezone.now().date():
            raise ValidationError({'finalDate': "לא ניתן לקבוע תאריך יעד שחל בעבר!"})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title