from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('Nonveg/', views.nonveg, name='nonveg'),
    path('Veg/', views.veg, name='veg'),
    path('Drinks/', views.drinks, name='drinks'),
    path('addtocart/', views.addtocart, name='addtocart'),
]