from django.forms import ModelForm
from django import forms

#Importer la création de user de django : #
from django.contrib.auth.forms import UserCreationForm
#Importer les users créés
from django.contrib.auth.models import User

class CreateUserForm(UserCreationForm):
    #Pour mettre un placeholder sur mot de passe, il faut le faire en dehors de Meta
    password1 = forms.CharField(max_length=30, widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password2 = forms.CharField(max_length=30, widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    #Meta pour changer les options, les comportements d'un model class déjà existant
    #Ici on remplace UserCreationForm par CreateUserForm en changeant le Model Meta de UserCreationForm
    class Meta:
        model = User
        fields = [
            'username', 'email', 'password1', 'password2'
        ]
        # widgets= {
        #     'email': forms.EmailInput(attrs={'placeholder': 'Entrez votre e-mail'}),
        #     'username': forms.TextInput(attrs={'placeholder': 'Nom d\'utilisateur'})
        # }


