from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.template.loader import render_to_string

from .forms import ContactForm

# Create your views here.
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

#Pour vérifier que le formulaire est valide (print dans la console VS Code)
        if form.is_valid():
            print('Formulaire Valide')

#Enregistrer les données du formulaire
            email = form.cleaned_data['email']
            nom = form.cleaned_data['nom']
            sujet = form.cleaned_data['sujet']
            message = form.cleaned_data['votre_message']

#Avoir un rendu html du mail
            html = render_to_string('contact/emails/contactform.html', {
                'nom':nom,
                'email':email,
                'sujet':sujet,
                'message':message

            })
#Depuis et vers où + comment envoyer le mail
            send_mail(f'\"{sujet}\" de {nom}',
                    message,
                    email ,
                    ['chloe.fersing@yahoo.fr'],
                    html_message=html)
            
#Pour faire revenir à la page contact, formulaire vide
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', 
    {'form':form})