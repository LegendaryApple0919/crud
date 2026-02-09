from django import forms
from .models import Items,BlogModel

class item_form(forms.ModelForm):
     class Meta:
          model = Items
          fields  = ('__all__')
     
class Blog_form(forms.ModelForm):
    class Meta:
        model = BlogModel
        fields = ['title','author','content']
    