from django import forms
from Lost_item.models import Lost_items
class Lost_Items(forms.ModelForm):
    class Meta:
        model=Lost_items
        fields=['item_name','desc','category','location_lost','date_lost','image','contact_details','status']

        widgets={
            'date_lost':forms.DateInput(
                attrs={
                    'type':'date' 
                }
            )
        }
    desc=forms.CharField(
        label="Description",
        widget=forms.Textarea(
            attrs={
                'rows':5
            }
        )
    )
    image=forms.ImageField(required=False)
