from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student

# Create your views here.


def student_view(request):
    students = Student.objects.all()
    return render(
        request, template_name="student_list.html", context={"students": students}
    )


def create_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, template_name="student_form.html", context={"form": form})


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        data = request.POST
        form = StudentForm(data, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_list")

    else:
        form = StudentForm(instance=student)
    return render(request, template_name="student_form.html", context={"form": form})


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")

    return render(
        request,
        template_name="student_delete.html",
        context={"student": student},
    )
