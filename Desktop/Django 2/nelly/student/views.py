from django.shortcuts import redirect, render, get_object_or_404
from .models import Student


# Create your views here.
def student_list(request):
    students=Student.objects.all()
    return render(request,'student/student.html',{'student':students})



def student_create(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            email=request.POST.get('email'),
        )
        return render(request,'students/form.html',{'title':'Add Student'})
    

    # Update

    def Student_update(request, id):
        student= get_object_or_404(Student, id=id)

        if request.method == 'POST':
            Student.name=request.POST.get('name')
            Student.age=request.POST.get('age')
            Student.email=request.POST.get('email')
            Student.save()
            return redirect('student_list')
        
        return render(request,'students/form.html',{'title': 'Update students','student':student})
    

    # Delete

    def student_delete(request,id):
        student=get_object_or_404(Student, id=id)
        Student.delete()
        return redirect('Student_list')

