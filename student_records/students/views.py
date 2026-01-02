from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import Group
from .models import Student, Course, Enrollment
from django.contrib.auth.models import User
from .forms import StudentForm, StudentProfileForm, CourseForm, EnrollmentForm

@login_required
def student_list(request):
    if not request.user.groups.filter(name='Admin').exists() and not request.user.groups.filter(name='Teacher').exists():
        return redirect('home')
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not request.user.groups.filter(name='Admin').exists() and not request.user.groups.filter(name='Teacher').exists() and request.user != student.user:
        return redirect('home')
    enrollments = Enrollment.objects.filter(student=student)
    return render(request, 'students/student_detail.html', {'student': student, 'enrollments': enrollments})

@login_required
def student_create(request):
    if not request.user.groups.filter(name='Admin').exists():
        return redirect('home')
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student created successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not request.user.groups.filter(name='Admin').exists():
        return redirect('home')
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if not request.user.groups.filter(name='Admin').exists():
        return redirect('home')
    if request.method == 'POST':
        student.user.delete()  # Delete associated user too
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'students/course_list.html', {'courses': courses})

@login_required
def course_create(request):
    if not request.user.groups.filter(name='Admin').exists():
        return redirect('home')
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course created successfully.')
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'students/course_form.html', {'form': form})

@login_required
def enrollment_create(request):
    if not request.user.groups.filter(name='Admin').exists() and not request.user.groups.filter(name='Teacher').exists():
        return redirect('home')
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Enrollment created successfully.')
            return redirect('student_detail', pk=form.cleaned_data['student'].pk)
    else:
        form = EnrollmentForm()
    return render(request, 'students/enrollment_form.html', {'form': form})

def home(request):
    context = {}
    if request.user.is_authenticated:
        context['is_admin'] = request.user.groups.filter(name='Admin').exists()
        context['is_teacher'] = request.user.groups.filter(name='Teacher').exists()
    return render(request, 'students/home.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group, created = Group.objects.get_or_create(name='Student')
            user.groups.add(student_group)
            login(request, user)
            messages.success(request, 'Registration successful. Please complete your profile.')
            return redirect('student_profile_create')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def student_profile_create(request):
    if hasattr(request.user, 'student'):
        return redirect('home')
    if request.method == 'POST':
        form = StudentProfileForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            messages.success(request, 'Profile created successfully.')
            return redirect('home')
    else:
        form = StudentProfileForm()
    return render(request, 'students/student_profile_form.html', {'form': form})

@login_required
def student_update_own(request):
    try:
        student = request.user.student
    except Student.DoesNotExist:
        return redirect('student_profile_create')
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentProfileForm(instance=student)
    return render(request, 'students/student_profile_form.html', {'form': form})
