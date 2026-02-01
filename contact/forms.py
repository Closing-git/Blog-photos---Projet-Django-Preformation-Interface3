from django import forms

class ContactForm(forms.Form):
    nom = forms.CharField(max_length=255)
    email = forms.EmailField()
    sujet = forms.CharField(max_length=255)
    #Textarea n'existe pas de base dans les form de django
    #Il faut donc utiliser un widget
    votre_message = forms.CharField(widget=forms.Textarea(attrs={'rows':8, 'cols':55}))
