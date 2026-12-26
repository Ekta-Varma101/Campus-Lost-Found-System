from django import forms
from Found_item.models import Found_items
class Found_Items(forms.ModelForm):
    class Meta:
        model=Found_items
        fields=['item_name','desc','category','location_found','date_found','image','contact_details','status']

        widgets={
            'date_found':forms.DateInput(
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
