from django.contrib import admin
from django.urls import path, include
from accounts.views import UserLoginView, home_view, register_view
from django.contrib.auth.views import LogoutView

from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),

    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', register_view, name='register'),

    path('courses/', include('courses.urls')),

    path('groups/', include('groups.urls')),
]