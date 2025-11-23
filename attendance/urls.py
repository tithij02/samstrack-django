from django.urls import path, re_path
from . import views

urlpatterns = [
    # Subject
    path('subject/get-all-subjects/', views.list_subjects),
    path('subject/get-subject-by-id/<int:id>/', views.get_subject),
    path('subject/delete-subject/<int:id>/', views.delete_subject),
    path('subject/update-subject/', views.update_subject),
    path('subject/add-subject/', views.create_subject),

    # Student
    path('student/add-student/', views.create_student),
    path('student/get-all-students/', views.list_students),
    path('student/get-student-by-id/<int:id>/', views.get_student),
    path('students/delete/<int:id>/', views.delete_student),
    path('student/update-student/', views.update_student),
    
    # User
    # user/register-user
    # user endpoints: support optional trailing slash to avoid APPEND_SLASH redirects
    re_path(r'^user/register-user/?$', views.register_user),
    re_path(r'^user/get-all-user/?$', views.list_users),
    re_path(r'^user/get-user-by-username/(?P<username>[^/]+)/?$', views.get_user_by_username),
    re_path(r'^user/delete-user-by-username/?$', views.delete_user_by_username),
    re_path(r'^user/update-user/?$', views.update_user),
    re_path(r'^user/login-user/?$', views.login_user),
    re_path(r'^user/get-all-admin/?$', views.list_admins),
    re_path(r'^user/get-all-faculty/?$', views.list_faculty),

    # Attendance
    path('attendance/take-attendance/', views.mark_attendance),
    path('attendance/get-all-attendance-records/', views.get_attendance),
    path('attendance/get-attendance-by-date-subject/<str:date>/<int:subject_id>/', views.get_attendance_by_date_subject),
    path('attendance/get-attendance-by-faculty/<str:username>/', views.get_attendance_by_faculty),
    path('attendance/get-attendance/<str:username>/<int:subject_id>/<str:date>/', views.get_attendance_by_faculty_subject_date),
]
