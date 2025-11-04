from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CarRentalForm, LoginForm
from .models import CarRentalUser
from .models import Booking
from .models import CarRequestt
from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.

def base(req):
    return render(req, 'base.html')

# Home page (form  page)
from django.shortcuts import render, redirect
from .models import CarRequestt
from django.db.models import Q

# Home page (form  page)

def home(request):
    if request.method == "POST":
        location = request.POST.get("location")
        date = request.POST.get("date")
        time = request.POST.get("time")
        drop_off = request.POST.get("drop_off")

        # Save in DB
        CarRequestt.objects.create(
            location=location,
            date=date,
            time=time,
            drop_off=drop_off
        )

        # Success message
        messages.success(request, " Booking added successfully!")

        # Redirect to detail page
        return redirect("booking_detail")

    return render(request, "home.html")


def booking_detail(request):
    query = request.GET.get("q")

    if query:
        bookings = (CarRequestt.objects.filter(location__icontains=query) |
                    CarRequestt.objects.filter(date__icontains=query) |
                    CarRequestt.objects.filter(time__icontains=query) |
                    CarRequestt.objects.filter(drop_off__icontains=query))
    else:
        bookings = CarRequestt.objects.all()

    bookings = bookings.order_by("id")
    return render(request, "booking_detail.html", {"bookings": bookings, "query": query})


# Edit1
def booking_edit1(request, pk):
    booking = get_object_or_404(CarRequestt, pk=pk)
    if request.method == "POST":
        booking.location = request.POST.get("location")
        booking.date = request.POST.get("date")
        booking.time = request.POST.get("time")
        booking.drop_off = request.POST.get("drop_off")
        booking.save()
        return redirect("booking_detail")
    return render(request, "booking_edit1.html", {"booking": booking})


# Delete1
def booking_delete1(request, pk):
    booking = get_object_or_404(CarRequestt, pk=pk)
    booking.delete()
    return redirect("booking_detail")


def premium(req):
    return render(req,'premium.html')

# LUXURY PORCHE
def luxury(req):
    return render(req,'luxury.html')

def porche_view(req):
    return render(req, 'porche.html')

def bmw_view(req):
    return render(req, 'bmw.html')

def lamborghini_view(req):
    return render(req, 'lamborghini.html')

def landing(req):
    return render(req,'landing.html')

def about(req):
    return render(req,'about.html')

def contact(req):
    return render(req,'contact.html')

def info(req):
    return render(req, 'info.html')

def fleet_standard(req):
    return render(req, 'fleet_standard.html')


#  Booking Form Page
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Q
from .models import Booking
from .forms import BookingForm
from reportlab.pdfgen import canvas


def car_detail(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            messages.success(request, "🎉 Your booking is successfully submitted!")
            return redirect("booking_card_list", pk=booking.pk)  # latest booking page pe redirect
    else:
        form = BookingForm()
    return render(request, "car_detail.html", {"form": form})


def booking_card_list(request, pk=None):
    # latest_booking safe way
    latest_booking = Booking.objects.filter(pk=pk).first()  # agar exist nahi karta toh None

    query = request.GET.get("q")
    if query:
        all_bookings = Booking.objects.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(trip_type__icontains=query) |
            Q(limousine__icontains=query) |
            Q(passengers__icontains=query) |
            Q(date__icontains=query) |
            Q(time__icontains=query) |
            Q(special_request__icontains=query)
        ).order_by("-created_at")
    else:
        all_bookings = Booking.objects.all().order_by("-created_at")

    return render(request, "booking_card_list.html", {
        "latest_booking": latest_booking,
        "all_bookings": all_bookings,
        "query": query,
    })


# Edit Booking
def booking_update_card(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if request.method == "POST":
        form = BookingForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, " Booking updated successfully!")
            return redirect("booking_card_list", pk=booking.pk)
    else:
        form = BookingForm(instance=booking)
    return render(request, "booking_edit.html", {"form": form})




def booking_delete_card(request, pk):
    booking = Booking.objects.filter(pk=pk).first()
    if booking:
        booking.delete()
        messages.success(request, " Booking deleted successfully!")
        # Redirect to the card list of the latest booking
        latest_booking = Booking.objects.order_by('-created_at').first()
        if latest_booking:
            return redirect("booking_card_list", pk=latest_booking.pk)
        else:
            # Agar koi booking nahi hai, car_detail page par jao
            return redirect("car_detail")
    else:
        messages.warning(request, " Booking already deleted or does not exist!")
        latest_booking = Booking.objects.order_by('-created_at').first()
        if latest_booking:
            return redirect("booking_card_list", pk=latest_booking.pk)
        else:
            return redirect("car_detail")  
        

        
def booking_duplicate_card(request, pk):
    booking = get_object_or_404(Booking, pk=pk)

    #  Duplicate banate hain (naya object create hoga)
    booking.pk = None   # id reset
    booking.save()

    messages.success(request, " Booking duplicated successfully!")
    return redirect("booking_card_list", pk=booking.pk)  # naye wale pk pe redirect

def booking_pdf(request, pk):
    booking = get_object_or_404(Booking, pk=pk)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="booking_{booking.pk}.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica", 14)
    p.drawString(100, 800, f"Booking Receipt - ID {booking.pk}")
    p.setFont("Helvetica", 12)

    details = [
        f"Name: {booking.name}",
        f"Email: {booking.email}",
        f"Phone: {booking.phone}",
        f"Trip Type: {booking.trip_type}",
        f"Limousine: {booking.limousine}",
        f"Passengers: {booking.passengers}",
        f"Date: {booking.date}",
        f"Time: {booking.time}",
        f"Special Request: {booking.special_request}",
    ]

    y = 760
    for line in details:
        p.drawString(100, y, line)
        y -= 20

    p.showPage()
    p.save()
    return response





def shop(req):
    return render(req, 'shop.html')

# Register
def register_user(req):
    if req.method == "POST":
        form = CarRentalForm(req.POST, req.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = form.cleaned_data["password"]  
            user.save()
            return redirect("login")  # register ke baad login pr bhej dega
    else:
        form = CarRentalForm()
    return render(req, "register.html", {"form": form})


# Login 
def login(req):
    if req.method == "POST":
        form = LoginForm(req.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            try:
                user = CarRentalUser.objects.get(email=email, password=password)

                #  Session set kre
                req.session["user_id"] = user.id
                req.session["user_name"] = user.name
                req.session["is_admin"] = user.is_admin

                # check admin or normal user
                if user.is_admin:
                    return redirect("admin_dashboard")  # admin page
                else:
                    return redirect("user_dashboard", user_id=user.id)  # user page
            except CarRentalUser.DoesNotExist:
                messages.error(req, "Invalid email or password")
    else:
        form = LoginForm()

    return render(req, "login.html", {"form": form})


 # User Dashboard 
def user_dashboard(req, user_id):
    if not req.session.get("user_id"):
        return redirect("login")  # agar login nhi toh bapas bje do
    user = CarRentalUser.objects.get(id=user_id)
    return render(req, "user_dashboard.html", {"user": user})


 # Admin Dashboard 
def admin_dashboard(req):
    if not req.session.get("is_admin"): #sirf admin ke liye
        return redirect("login")
    all_users = CarRentalUser.objects.all()
    return render(req, "admin_dashboard.html", {"users": all_users})


# Logout 
def logout_view(req):
    req.session.flush()  #session delete
    return redirect("login")


# Success (optional)
def success(req):
    return render(req, "success.html")



# luxury fiorm
from .forms import BookingForm1
from .models import Booking1

# . Card page wala function
def booking_view(req):
    success = False
    if req.method == "POST":
        form = BookingForm1(req.POST)
        if form.is_valid():
            form.save()
            success = True
    else:
        form = BookingForm1()

    bookings = Booking1.objects.all()
    return render(req, 'booking.html', {
        'form': form,
        'success': success,
        'bookings': bookings
    })

# 2. Success message + same page wala function
def booking_view_card(req ,pk):
    if req.method == "POST":
        form = BookingForm1(req.POST)
        if form.is_valid():
            booking = form.save()
            # save hone ke baad direct card page khulega
            return redirect('booking_card', pk=booking.pk)
    else:
        form = BookingForm1()
    return render(req, 'booking_card.html', {"form": form})

def booking_view_card(req, pk):
    booking = get_object_or_404(Booking, pk=pk)
    form = BookingForm1(instance=booking)
    return render(req, "booking_card.html", {"form": form, "booking": booking})



# Show all bookings
def booking_list(req):
    bookings = Booking1.objects.all()
    return render(req, 'booking_list.html', {'bookings': bookings})


# Edit booking
def booking_edit(req, pk):
    booking = get_object_or_404(Booking1, pk=pk)
    if req.method == "POST":
        form = BookingForm1(req.POST, instance=booking)
        if form.is_valid():
            form.save()
            return redirect('booking')  # ya jis page pe redirect karna ho
    else:
        form = BookingForm1(instance=booking)

    return render(req, 'booking_edit.html', {'form': form})


# Delete booking
def booking_delete(req, pk):
    booking = get_object_or_404(Booking1, pk=pk)
    booking.delete()
    return redirect('booking')   # yahan 'booking' usi naam ka url hai jo aapne booking list ke liye banaya h


# search query
from django.db.models import Q
def booking_search(req):
    query = req.GET.get('q')
    bookings = Booking1.objects.all()
    message = None

    if query:
        bookings = Booking1.objects.filter(
            Q(car__icontains=query) |
            Q(drop_location__icontains=query) |
            Q(pickup_location__icontains=query) |
            Q(pickup_date__icontains=query) |
            Q(drop_date__icontains=query) |
            Q(pickup_time__icontains=query) |
            Q(drop_time__icontains=query)
        )

        if not bookings.exists():
            message = f'"{query}" se related koi booking nahi mili.'

    return render(req, 'booking.html', {   # jisme table hai
        'bookings': bookings,
        'query': query,
        'message': message
    })

# comments section
from django.shortcuts import render, redirect
from .models import Comment
from .forms import CommentForm

def comment_view(req):
    comments = Comment.objects.all().order_by('-created_at')  

    if req.method == "POST":
        form = CommentForm(req.POST, req.FILES)
        if form.is_valid():
            form.save()
            #  Comment save hone ke baad redirect directly to comments list
            return redirect("comment_list")
    else:
        form = CommentForm()

    return render(req, "comment_page.html", {"form": form, "comments": comments})


def comment_list(req):
    query = req.GET.get('q')
    if query:
        comments = Comment.objects.filter(name__icontains=query) | Comment.objects.filter(comment__icontains=query)
    else:
        comments = Comment.objects.all().order_by('-created_at')
    return render(req, "comment_list.html", {"comments": comments, "query": query})

#  Edit comment
def comment_edit(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST, request.FILES, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("comment_list")
    else:
        form = CommentForm(instance=comment)
    return render(request, "comment_edit.html", {"form": form})

#  Delete comment
def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    comment.delete()
    return redirect("comment_list")