from django.urls import include,path
from . import views



urlpatterns = [
    path('', views.home),
    path('courses/', views.get_courses),
    path('courses/create/', views.create_course),
    path('courses/delete/<int:id>/', views.delete_course),
    path('courses/update/<int:id>/', views.update_course),
    path('course/', views.course),
    path('api/courses/', views.course_list),
    
]
