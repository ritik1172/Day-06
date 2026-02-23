from django.shortcuts import render
from .forms import StudentForm
from .models import Student
# Create your views here.

def student_create(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'success.html', {'form': form})
    return render(request, 'student.html', {'form': form})

def show_student(request):
    students = Student.objects.all()
    return render(request, 'showstudent.html', {'students': students})
    