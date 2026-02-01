from django.shortcuts import render, redirect


#Importer la création de user de django : #
from django.contrib.auth.forms import UserCreationForm
from .forms import CreateUserForm
#Importer les messages d'erreur/succès des forms pour pouvoir les modifier : #
from django.contrib import messages
#Importer pour l'authentification
from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required

# Create your views here.

def registerPage(request):
    #Si on est déjà connecté, alors on est redirigé vers le main
    if request.user.is_authenticated:
        return redirect('main')
    
    else:
        form=CreateUserForm

        if request.method == 'POST' :
            form = CreateUserForm(request.POST)
            if form.is_valid():
                form.save()

                #Récupérer le username du form pour pouvoir le mettre dans le message success
                user = form.cleaned_data.get('username')
                messages.success(request, 'Votre compte \"' + user + '\" a été créé.')

                return redirect('login')

    return render(request, 'users/register.html', {'form':form})

def loginPage(request):
    #Si on est déjà connecté, alors on est redirigé vers le main
    if request.user.is_authenticated:
        return redirect('main')
    
    else:
        if request.method =='POST':
            username=request.POST.get('username')
            password=request.POST.get('password')

            user = authenticate(request, username=username, password=password)
        #Vérifier si le user existe
            if user is not None:
                login(request, user)
                return redirect('main')
            
            else:
                messages.info(request, 'Le nom d\'utilisateur ou le mot de passe est incorrect.')
                return render(request, 'users/login.html')

    return render(request, 'users/login.html')

def logoutUser(request):
    logout(request)
    return redirect('login')