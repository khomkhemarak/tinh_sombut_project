from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import ExtendedUserCreationForm
from .models import Trip, Booking

# Existing home view...
def trip_list(request):
    trips = Trip.objects.all().order_by('departure_time')
    return render(request, 'tickets/home.html', {'trips': trips})

###################################
########## Register view ##########
###################################

def register(request):
    if request.method == 'POST':
        # Use ExtendedUserCreationForm instead of UserCreationForm
        form = ExtendedUserCreationForm(request.POST) 
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        # Use ExtendedUserCreationForm here too for the empty page
        form = ExtendedUserCreationForm() 
    
    for field in form.fields.values():
        field.help_text = ''

    return render(request, 'registration/register.html', {'form': form})

###################################
########## Booking view ###########
###################################

@login_required # Gen Z logic: You must be logged in to book!
def book_trip(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)
    
    # Create the booking
    Booking.objects.create(user=request.user, trip=trip)
    
    # For now, redirect home. Later you can redirect to "My Bookings"
    return redirect('home')

login_required
def my_bookings(request):
    # This fetches only the bookings belonging to the logged-in user
    bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
    return render(request, 'tickets/my_bookings.html', {'bookings': bookings})