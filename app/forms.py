from django import forms
from .models import CarRentalUser
from .models import UserRegister
# from .models import Comment


class CarRentalForm(forms.ModelForm):
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Confirm Password"})
    )

    class Meta:
        model = CarRentalUser
        fields = ["name", "email", "contact", "image", "document", "password"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Enter Name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Enter Email"}),
            "contact": forms.TextInput(attrs={"placeholder": "Enter Contact"}),
            "password": forms.PasswordInput(attrs={"placeholder": "Enter Password"}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password != confirm_password:
            raise forms.ValidationError("Password and Confirm Password do not match.")



class RegisterForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = UserRegister
        fields = ['name', 'email', 'contact', 'image', 'document', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password")
        p2 = cleaned_data.get("confirm_password")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match")
        return cleaned_data


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)



# from ke liye
from .models import Booking
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'trip_type', 'limousine', 'date', 'time', 'passengers', 'special_request']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

# luxury form
from .models import Booking1
class BookingForm1(forms.ModelForm):
    class Meta:
        model = Booking1
        fields = '__all__'
        widgets = {
            'pickup_date': forms.DateInput(attrs={'type': 'date'}),
            'pickup_time': forms.TimeInput(attrs={'type': 'time'}),
            'drop_date': forms.DateInput(attrs={'type': 'date'}),
            'drop_time': forms.TimeInput(attrs={'type': 'time'}),
        }

# Comments section
from .models import Comment
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['comment', 'name', 'email', 'website', 'profile_image']







