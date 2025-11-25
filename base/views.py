from django.shortcuts import render, get_object_or_404, redirect
from .models import Flight, Booking

def home(request):
    q_from = request.GET.get('from', '').strip()
    q_to = request.GET.get('to', '').strip()

    flights = Flight.objects.all()

    if q_from:
        flights = flights.filter(depart__icontains=q_from)
    if q_to:
        flights = flights.filter(arrive__icontains=q_to)

    context = {
        'flights': flights,
        'q_from': q_from,
        'q_to': q_to,
    }
    return render(request, 'home.html', context)


def book_flight(request, id):
    flight = get_object_or_404(Flight, id=id)

    if request.method == "POST":
        Booking.objects.create(
            flight=flight,
            passenger_name=request.POST['name'],
            passenger_email=request.POST['email'],
            passenger_phone=request.POST['phone'],
            passenger_address=request.POST['address']
        )
        return redirect('my_bookings')

    return render(request, 'book_flight.html', {'flight': flight})

def my_bookings(request):
    bookings = Booking.objects.all().order_by('-booked_at')
    return render(request, 'bookings.html', {'bookings': bookings})


def update_booking(request, booking_id):
    book = get_object_or_404(Booking, id=booking_id)

    if request.method == "POST":
        book.passenger_name = request.POST.get("name")
        book.passenger_email = request.POST.get("email")
        book.passenger_phone = request.POST.get("phone")
        book.seats = int(request.POST.get("seats"))
        book.save()
        return redirect("my_bookings")

    return render(request, 'update_booking.html', {'book': book})

def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    booking.delete()
    return redirect('my_bookings')

def history(request):
    return render(request,'history.html')

def profile(request):
    return render(request, 'profile.html')

def login(request):
    return render(request,'login.html')

