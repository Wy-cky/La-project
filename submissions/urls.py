from django.urls import path
from . import views

urlpatterns = [
    path('submit/<int:assignment_id>/', views.submit_lab, name='submit_lab'),
    path('my-submissions/', views.my_submissions, name='my_submissions'),
]