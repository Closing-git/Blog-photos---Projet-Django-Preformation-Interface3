from django import forms
from django.forms import ModelForm
from .models import Commentary

class CommentaryCreateForm(ModelForm):
    class Meta:
        model = Commentary
        fields = [
            'commentary_body'
        ]
        widgets = {
            'commentary_body' : forms.Textarea(attrs={"placeholder" : "Ecrivez votre message...", 'rows':5, 'cols':55})

        }
        labels= {
            'commentary_body':'Votre message'

        }