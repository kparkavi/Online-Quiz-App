from django.contrib import admin
from django.urls import path
from quiz_app import views

urlpatterns = [
    path('register/',views.register,name='register'),
    path('login/',views.login_user,name='login'),
    path('logout/',views.logout_user,name='logout'),
    path('quiz/',views.quiz_view,name='quiz'),
    path('my-results/',views.my_results,name='my_results'),
    path('',views.home,name='home'),
]

