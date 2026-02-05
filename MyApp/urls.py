from django.urls import path
from django.contrib.auth import views as auth_views
from MyApp import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tasks/', views.tasks, name='tasks'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('update_status/<str:status_name>/<int:task_id>', views.update_status, name='update_status'),
    path('status/<str:status_name>/', views.getByStatus, name='status'),
    path('tasks/update/<int:task_id>/', views.update_task, name='update_task'),
    path('tasks/delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('tasks/claim/<int:task_id>/', views.claim_task, name='claim_task'),
    path('worker/<str:worker_id>/', views.getByWorker, name='get_by_worker'),
]