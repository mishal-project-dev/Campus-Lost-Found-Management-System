from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-lost/', views.add_lost, name='add_lost'),
    path('add-found/', views.add_found, name='add_found'),
    path('lost-items/', views.lost_items, name='lost_items'),
    path('found-items/', views.found_items, name='found_items'),
]

