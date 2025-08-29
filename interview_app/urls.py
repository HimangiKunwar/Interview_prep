from django.urls import path
from . import views

urlpatterns=[
    path('',views.index, name='index'),
    path('get_question/', views.get_question, name='get_question'),
    path('evaluate/',views.evaluate, name='evaluate'),
    path('login/',views.login_view, name="login_view"),
    path('register/',views.register, name="register"),
    path('logout/',views.logout_view, name="logout_view"),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('my_score/', views.my_score, name='my_score'),
]