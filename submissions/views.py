from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from labs.models import WeeklyAssignment
from .models import Submission
from datetime import datetime

@login_required
def submit_lab(request, assignment_id):
    assignment = get_object_or_404(WeeklyAssignment, id=assignment_id)
    
    # Check if student is in the group
    if not assignment.group.members.filter(user=request.user).exists():
        messages.error(request, "You are not part of this group.")
        return redirect('dashboard')

    # Check deadline
    if datetime.now().date() > assignment.deadline.date():
        messages.warning(request, "Deadline has passed for this lab!")

    if request.method == 'POST':
        file = request.FILES.get('report_file')
        if file:
            submission = Submission.objects.create(
                assignment=assignment,
                file=file,
            )
            # Add current student as signer
            submission.signed_by.add(request.user.studentprofile)
            messages.success(request, "Lab submitted successfully!")
            return redirect('my_submissions')
        else:
            messages.error(request, "Please upload a file.")

    context = {
        'assignment': assignment,
        'is_late': datetime.now().date() > assignment.deadline.date()
    }
    return render(request, 'submissions/submit_lab.html', context)


@login_required
def my_submissions(request):
    submissions = Submission.objects.filter(
        assignment__group__members__user=request.user
    ).select_related('assignment__lab')
    
    context = {'submissions': submissions}
    return render(request, 'submissions/my_submissions.html', context)