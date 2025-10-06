from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from Learners.forms import LearnerProfileForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from Learners.models import Learner, Enrollment


@login_required
def studentDashboard(request):
    if request.method == 'POST':
        form = LearnerProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('StudentDashboard:student-dashboard') + '?tab=Profile')
    else:
        form = LearnerProfileForm(instance=request.user)

    learner = Learner.objects.get(email=request.user.email)
    # Get all enrollments for the current learner
    enrollments = Enrollment.objects.filter(learner=learner)

    # Pass the enrollments to the template
    context = {
        'user': request.user,
        'form': form,
        'enrollments': enrollments,
    }
    

    return render(request, 'StudentDashboard/student-dashboard.html', {'user': request.user, 'form': form, })