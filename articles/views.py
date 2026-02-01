from django.shortcuts import render, get_object_or_404, redirect
from articles import comment_form
from django.urls import reverse
from .comment_form import CommentaryCreateForm
from .models import Article, Commentary
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required

# Create your views here.

def display_articles(request):
    all_articles = Article.objects.all().order_by("-creation_date")
    
    return render(request, "articles/main.html", {"all_articles":all_articles})

def article_detail(request, article_id):
    article= get_object_or_404(Article, id=article_id)
    total_likes=article.total_likes()
    total_commentaries=article.total_commentaries()
    
    liked=False
    #Si à cet article, il y a un like du request user alors:
    if article.likes.filter(id=request.user.id).exists():
        liked=True
    return render(request, "articles/article.html", 
                {"article": article , "total_likes":total_likes, "total_commentaries":total_commentaries, "liked":liked })



def a_propos(request):
    return render(request, "articles/a_propos.html")



def galerie(request):
    all_photos = Article.objects.all().order_by("-creation_date")
    return render(request, "articles/galerie.html", {"all_photos":all_photos})



##POUR RESTREINDRE UNE PAGE UNIQUEMENT AUX UTILISATEURS CONNECTES
@login_required(login_url='login')
def commentaire(request, article_id):
    article=get_object_or_404(Article, id=article_id)

    commentform=CommentaryCreateForm()
#Pour ajouter dans le return uniquement le context et pas toutes les datas
    context = {
        'article' : article,
        'commentform':commentform,
    }

    return render (request, "articles/commentaire.html", context)


##POUR RESTREINDRE UNE PAGE UNIQUEMENT AUX UTILISATEURS CONNECTES
@login_required(login_url='login')
def comment_sent(request, article_id):
    article=get_object_or_404(Article, id=article_id)

    if request.method == 'POST':
        form= CommentaryCreateForm(request.POST)
        if form.is_valid:
            commentary= form.save(commit=False)
            commentary.commentary_name = request.user
            commentary.parent_article = article
            commentary.save()
# RENVOYER A LA PAGE ARTICLE DETAIL EN QUESTION
    return HttpResponseRedirect(reverse('article_detail', args=[str(article_id)]))

def LikeView(request, article_id):
    article=get_object_or_404(Article, id=request.POST.get('art_id'))
    liked=False
# Si le post est liké
    if article.likes.filter(id=request.user.id).exists():
        article.likes.remove(request.user)
        liked=False
    else:
        article.likes.add(request.user)
        liked=True
    
# RENVOYER A LA PAGE ARTICLE DETAIL EN QUESTION
    return HttpResponseRedirect(reverse('article_detail', args=[str(article_id)]))
