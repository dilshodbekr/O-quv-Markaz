from django.db import models
from accounts.models import CustomUser, TimeStampedModel

class StudentProfile(TimeStampedModel):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='student_profile',
        limit_choices_to={'role': CustomUser.Role.STUDENT},
    )
    birth_date = models.DateField(null=True, blank=True)
    parent_phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return str(self.user)

    @property
    def coin_balance(self):

        if hasattr(self, 'coin_transactions'):
            result = self.coin_transactions.aggregate(total=models.Sum('amount'))
            return result['total'] or 0
        return 0