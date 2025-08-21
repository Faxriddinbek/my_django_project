from django.urls import path

from pages.views import home_page_views, hobby_page_views, teacher_page_views

app_name = 'pages'

urlpatterns = [
    path('', home_page_views, name = "home"),
    path('hobby', hobby_page_views, name = "hobby"),
    path('teacher', teacher_page_views, name = "teacher"),
]