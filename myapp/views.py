from django.shortcuts import render

# Create your views(fuctions) here.
#function to display index.html page
def index(request):
    return render(request, 'index.html')

#function to display about.html page
def about(request):
    return render(request, 'about.html')

#function to display products.html page
def products(request):
    return render(request, 'products.html')
