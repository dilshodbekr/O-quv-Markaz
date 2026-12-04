from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView
from .models import CustomUser

# from models import CustomUser
from students.models import StudentProfile
from teachers.models import TeacherProfile
from groups.models import Group
from django.contrib.auth import login
from .forms import UserRegistrationForm

# from django.shortcuts import render
# from accounts.models import StudentProfile
# from groups.models import Group
#
#
# # schedule yoki attendance modellaringiz bo'lsa ularni ham import qilasiz
# from django.shortcuts import render
# from students.models import StudentProfile
# from groups.models import Group




def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            if user.role == CustomUser.Role.STUDENT:
                StudentProfile.objects.create(user=user)
            elif user.role == CustomUser.Role.TEACHER:
                TeacherProfile.objects.create(user=user)

            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()

    return render(request, 'registration/register.html', {'form': form})

def home_view(request):
    total_students = StudentProfile.objects.count()
    total_groups = Group.objects.count()

    context = {
        'total_students': total_students,
        'total_groups': total_groups,
    }

    if request.user.is_authenticated:
        context['user_role'] = request.user.role

        if hasattr(request.user, 'student_profile'):
            context['my_groups'] = request.user.student_profile.group_students.all()
        elif hasattr(request.user, 'teacher_profile'):
            context['my_teaching_groups'] = request.user.teacher_profile.group_teachers.all()

    return render(request, 'index.html', context)

class UserLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user
        if user.is_authenticated:
            if user.role == 'admin' or user.is_superuser:
                return '/admin/'
            elif user.role == 'teacher':
                return '/'  # Keyinchalik o'qituvchi sahifasiga o'zgartiramiz
            elif user.role == 'student':
                return '/'  # Keyinchalik o'quvchi sahifasiga o'zgartiramiz
        return super().get_success_url()