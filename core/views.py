
from django.shortcuts import render, redirect
from django.contrib import messages

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def products(request):
    return render(request, 'products.html')

def impact(request):
    return render(request, 'impact.html')

def partners(request):
    return render(request, 'partners.html')



def pickup(request):
    if request.method == "POST":
        # You can later save to database here

        name = request.POST.get('name')

        messages.success(request, f"Thank you {name}, your pickup request has been submitted successfully! 🚛")

        return redirect('pickup')

    return render(request, 'pickup.html')

def FAQs(request):
    return render(request, 'FAQs.html')

def contact(request):
    return render(request, 'contact.html')