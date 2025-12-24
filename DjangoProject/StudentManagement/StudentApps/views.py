from django.shortcuts import get_object_or_404, render,redirect
from django.contrib import messages
from .models import Students
# Create your views here.

def list(request):
    students = Students.objects.all()
    return render(request, 'list.html', {'students': students})

def form(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        address = request.POST['address']
        new_student = Students(Name=name, Email=email, Age=age, Address=address)
        new_student.save()
        return render(request, 'form.html',{'success_message': True})

    else:
      return render(request, 'form.html')
def edit(request, Student_id):
    student = get_object_or_404(Students, Student_id=Student_id)
    if request.method == "POST":
        student.Name = request.POST.get("name")
        student.Email = request.POST.get("email")
        student.Age = request.POST.get("age")
        student.Address = request.POST.get("address")
        student.save()
        messages.success(request, "Student updated successfully!")
        return redirect("list")
    return render(request, "edit.html", {"student": student})


def delete(request, student_id):
    if request.method == "POST":
        student = get_object_or_404(Students, Student_id=student_id)
        student.delete()
        messages.success(request, "Student deleted successfully")
        return redirect('list')

    return redirect('list')
