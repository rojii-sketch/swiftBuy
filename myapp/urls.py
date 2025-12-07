
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
#path to different pages,first section before the first comma in the path, is for the name of the page to be searched
#second part is for the function to be called from views.py file
#the name parameter is used to refer to the url in the html files
     path('', views.index, name ='index'),


     path('about/', views.about,name ='about'),

     path('products/', views.products,name ='products'),
]
