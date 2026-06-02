from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


@login_required
def dashboard(request):
    context = {'user': request.user}

    # Admin
    if request.user.is_admin or request.user.is_staff:
        context['role'] = 'admin'
        return render(request, 'admin_dashboard.html', context)

    # Lecturer
    elif getattr(request.user, 'is_lecturer', False):
        context['role'] = 'lecturer'
        return render(request, 'lecturer_dashboard.html', context)

    # Student
    else:
        try:
            from labs.models import WeeklyAssignment
            from grading.models import Grade

            assignments = WeeklyAssignment.objects.filter(
                group__members__user=request.user
            ).select_related('lab', 'unit')

            grades = Grade.objects.filter(student__user=request.user)

            context['assignments'] = assignments
            context['grades'] = grades
        except:
            context['assignments'] = []
            context['grades'] = []

        context['role'] = 'student'
        return render(request, 'student_dashboard.html', context)