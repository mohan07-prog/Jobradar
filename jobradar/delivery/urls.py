from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('open_signup', views.open_signup, name='open_signup'),
    path('signup', views.open_signup, name='signup'),
    path('open_signin', views.open_signin, name='open_signin'),
    path('signin', views.signin, name="signin"),
    path('admin_home/', views.admin_home, name='admin_home'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('open_add_job/', views.open_add_job, name='open_add_job'),
    path('add_job/', views.add_job, name='add_job'),
    path('show_job/', views.show_job, name='show_job'),
    path('update_job/<int:job_id>/', views.open_update_job, name='open_update_job'),
    path('update_job/save/<int:job_id>/', views.update_job, name='update_job'),
    path('delete_job/<int:job_id>/', views.delete_job, name='delete_job'),
    path('manage_openings/<int:job_id>/', views.open_manage_openings, name='open_manage_openings'),
    path('view_manage/', views.view_manage, name='view_manage'),
    path('view_job_by_id/', views.view_job_by_id, name='view_job_by_id'),
    path('search_jobs/', views.search_jobs, name='search_jobs'),
    path('jobseeker_home/', views.jobseeker_home, name='jobseeker_home'),
    path('jobseeker_logout/', views.jobseeker_logout, name='jobseeker_logout'),
    path('view_details/<int:job_id>/', views.view_job_details, name='view_job_details'),
    path('saved_jobs/', views.saved_jobs, name='saved_jobs'),
    path('save_job/<int:job_id>/', views.save_job, name='save_job'),
    path('remove_saved_job/<int:saved_id>/',views.remove_saved_job,name='remove_saved_job'),
]