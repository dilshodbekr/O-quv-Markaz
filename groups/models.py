from django.db import models
from courses.models import Course
from teachers.models import TeacherProfile
from students.models import StudentProfile


class Group(models.Model):
    name = models.CharField(max_length=100, verbose_name="Guruh nomi")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True, related_name='groups',
                               verbose_name="Kurs")


    teacher = models.ForeignKey(TeacherProfile, on_delete=models.SET_NULL, null=True, blank=True,
                                related_name='group_teachers', verbose_name="O'qituvchi")


    students = models.ManyToManyField(StudentProfile, blank=True, related_name='group_students',
                                      verbose_name="Talabalar")

    start_date = models.DateField(null=True, blank=True, verbose_name="Boshlanish sanasi")
    is_active = models.BooleanField(default=True, verbose_name="Faolmi")

    class Meta:
        verbose_name = "Guruh"
        verbose_name_plural = "Guruhlar"
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.name} ({self.course.title if self.course else ''})"