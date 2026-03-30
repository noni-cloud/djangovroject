from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.home, name='my_home'),
    path('about/', views.about, name='my_about'),
    path('book/', views.book, name='my_book'),
    path('index/', views.index, name='my_index'),
    path('menu/', views.menu, name='my_menu')
]