from django.db import models
from accounts.models import CustomUser

class TeacherProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='teacher_profile')
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username