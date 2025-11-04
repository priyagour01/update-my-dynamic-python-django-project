"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from app import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import messages


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # FIRST FORM PATH
    path("", views.home, name="home"),
    path("bookings/", views.booking_detail, name="booking_detail"),
    path("bookings/edit1/<int:pk>/", views.booking_edit1, name="booking_edit1"),
    path("bookings/delete1/<int:pk>/", views.booking_delete1, name="booking_delete1"),

    path('premium/',views.premium,name='premium'),
    # LUXURY PORCHE
    path('luxury/',views.luxury,name='luxury'),
    path('luxury/porche/', views.porche_view, name='porche'),
    path('luxury/bmw/', views.bmw_view, name='bmw'),
    path('luxury/lamborghini/', views.lamborghini_view, name='lamborghini'),

    path('landing/',views.landing,name='landing'),

    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),

    path('info/',views.info,name='info'),
    path('fleet_standard/',views.fleet_standard,name='fleet_standard'),
    
    # car all booking
    path("car/", views.car_detail, name="car_detail"),
    path("booking/<int:pk>/cards/", views.booking_card_list, name="booking_card_list"),
    path("booking/<int:pk>/update/", views.booking_update_card, name="booking_update_card"),
    path("booking/<int:pk>/delete/", views.booking_delete_card, name="booking_delete_card"),
    path("booking/<int:pk>/duplicate/", views.booking_duplicate_card, name="booking_duplicate_card"),
    path("booking/<int:pk>/pdf/", views.booking_pdf, name="booking_pdf"),

    # luxury form
    path('booking/', views.booking_view, name='booking'),
    path('booking-list/', views.booking_list, name='booking_list'),
    path('booking-edit/<int:pk>/', views.booking_edit, name='booking_edit'),
    path('booking-delete/<int:pk>/', views.booking_delete, name='booking_delete'),
    path('booking/search/', views.booking_search, name='booking_search'),
    
    # add to card
    path('booking/', views.booking_view_card, name='booking'),
    path("booking/<int:pk>/card/", views.booking_view_card, name="booking_card"),
    path('booking-card-view/', views.booking_view_card, name='booking_view_card'),
    path('booking/<int:pk>/card/', views.booking_view_card, name='booking_card_view'),
    path("booking-card-view/<int:pk>/", views.booking_view_card, name="booking_card_view"),

#   Comments Section  
    path("comments/", views.comment_view, name="comment_page"),
    path("comments/all/", views.comment_list, name="comment_list"),
    path("comments/edit/<int:pk>/", views.comment_edit, name="comment_edit"),
    path("comments/delete/<int:pk>/", views.comment_delete, name="comment_delete"),
    
    path('shop/',views.shop ,name='shop'),
    path("register/", views.register_user, name="register"),         
    path("login/", views.login, name="login"),                       
    path("logout/", views.logout_view, name="logout"),                
    path("user/<int:user_id>/", views.user_dashboard, name="user_dashboard"),  
    path("admin/dashboard/", views.admin_dashboard, name="admin_dashboard"),   
    # path("success/", views.success, name="success"), 

    
  
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

