from django.urls import path
from .views import LoginView, RegisterUserView
from .views import InternshipApplicationCreateView
urlpatterns = [
    path('login/', LoginView.as_view()),
    path('register-user/', RegisterUserView.as_view()),
    path('apply/', InternshipApplicationCreateView.as_view(), name='internship-apply'),
]
