from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_create, name='student-create'),
    path('show/', views.show_student, name='show-student'),
]