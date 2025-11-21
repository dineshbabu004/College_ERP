from django.shortcuts import render, redirect
from .models import Student, Staff, Subject, Department
from .forms import StudentForm, SubjectForm, StaffForm, DepartmentForm


def home(request):
    return render(request, 'home.html')


def dashboard(request):
    context = {
        "students": Student.objects.count(),
        "staff": Staff.objects.count(),
        "subjects": Subject.objects.count(),
        "department": Department.objects.count(),
    }
    return render(request, "dashboard.html", context)


def student_list(request):
    data = Student.objects.all()
    return render(request, "student_list.html", {"data": data})

def add_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        department = request.POST.get("department")
        email = request.POST.get("email")
        
        Student.objects.create(name=name,department=department,email=email)
        return redirect("student_list")
    return render(request, "form_design.html", {
        "title": "Add Student",
        "back_url": "/students/",
    })

def edit_student(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "student_add.html", {"form": form})


def delete_student(request, id):
    Student.objects.get(id=id).delete()
    return redirect("student_list")


def staff_list(request):
    data = Staff.objects.all()
    return render(request, "staff_list.html", {"data": data})


def add_staff(request):
    form = StaffForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("staff_list")
    return render(request, "staff_form.html", {
        "form": form,
        "title": "Add_Staff",
    })


def subject_list(request):
    data = Subject.objects.all()
    return render(request, "subject_list.html", {"data": data})

def subject_add(request):
    form = SubjectForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('subject_list')
    return render(request, "subject_form.html", {
        "form": form,
        "title": "Add Subject",
    })


def dept_list(request):
    data = Department.objects.all()
    return render(request, "dept_list.html", {"data": data})


def dept_add(request):
    form = DepartmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("dept_list")
    return render(request, "form_design.html", {"form": form})
