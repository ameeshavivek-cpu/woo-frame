from django.urls import path

from woo_app import views

urlpatterns = [
    path('students/', views.studentsView),
]