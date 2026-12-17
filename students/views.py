
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def create_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            roll_no=request.POST.get('roll_no'),
            email=request.POST.get('email'),
            age=request.POST.get('age')
        )
        return redirect('read')

    return render(request, 'create.html')


def read_students(request):
    students = Student.objects.all()
    total_students = students.count()

    return render(request, 'read.html', {
        'students': students,
        'total_students': total_students
    })


def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.roll_no = request.POST.get('roll_no')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.save()

        return redirect('read')

    return render(request, 'update.html', {'student': student})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()

    return redirect('read')
