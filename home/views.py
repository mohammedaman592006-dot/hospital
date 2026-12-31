from django.shortcuts import render, redirect
from .forms import Bookingform
from .models import Department, Doctors


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'About.html')


def booking(request):
    if request.method == "POST":
        form = Bookingform(request.POST)

        if form.is_valid():
            form.save()
            return render(request, 'confirmation.html')
        

    else:
        form = Bookingform()

    return render(request, 'Booking.html', {'form': form})


def doctors(request):
    dict_docs = {
        'doctors': Doctors.objects.all()
    }
    return render(request, 'Doctors.html', dict_docs)


def contacts(request):
    return render(request, 'Contacts.html')


def department(request):
    dict_dept = {
        'dept': Department.objects.all()
    }
    return render(request, 'Department.html', dict_dept)