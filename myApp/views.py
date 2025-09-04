from django.shortcuts import render

# Create your views here.
def home(request):
    context={}
    return render(request, 'app/home.html', context)

def register(request):
    context={}
    return render(request, 'app/register.html', context)

def nonveg(request):
    context={}
    return render(request, 'app/nonveg.html', context)

def veg(request):
    context={}
    return render(request, 'app/veg.html', context)

def drinks(request):
    context={}
    return render(request, 'app/drinks.html', context)

def addtocart(request):
    context={}
    return render(request, 'app/addtocart.html', context)
