from django import forms
from .models import ParkingSpace


class ParkingSpaceForm(forms.ModelForm):


    class Meta:
        model = ParkingSpace
        fields = [
            "title",
            "description",
            "address",
            "city",
            "vehicle_type",
            "price_per_hour",
            "latitude",
            "longitude",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Example: Covered Parking Near Main Market"
        }),

        "description": forms.Textarea(attrs={
            "class": "form-control",
            "rows": 4,
            "placeholder": "Describe your parking space..."
        }),

        "address": forms.TextInput(attrs={
              "class": "form-control",
                "placeholder": "Enter complete address"
        }),
        "city": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter city or locality"
        }),
        
        "vehicle_type": forms.Select(attrs={
                "class": "form-select"
        }),
       "price_per_hour": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Price per hour",
                "min": "1",
                "step": "0.01"
            }),

        }

    def clean_price_per_hour(self):
        price = self.cleaned_data["price_per_hour"]

        if price <= 0:
            raise forms.ValidationError(
                "Price must be greater than zero."
            )

        return price

    def clean(self):
        data = super().clean()
        if (data.get("latitude") is None) != (data.get("longitude") is None):
            raise forms.ValidationError("Enter both latitude and longitude, or leave both blank.")
        return data

