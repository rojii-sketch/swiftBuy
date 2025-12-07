
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),


#configure your app's URLs here
    path('', include('myapp.urls')),
]
