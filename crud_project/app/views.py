from django.shortcuts import render
# app/views.py
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# CREATE
def create_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('read')
    return render(request, 'create.html', {'form': form})


# READ
def read_students(request):
    students = Student.objects.all()
    return render(request, 'read.html', {'students': students})


# UPDATE
def update_student(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('read')
    return render(request, 'update.html', {'form': form})


# DELETE
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('read')
# Create your views here.
