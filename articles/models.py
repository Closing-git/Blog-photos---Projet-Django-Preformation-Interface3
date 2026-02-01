from django.db import models
from datetime import datetime
from django.utils.timezone import now


from django.db.models.signals import pre_delete
from django.dispatch.dispatcher import receiver
from users.forms import User

# Create your models here.

# ARTICLE
class Article(models.Model):
    creation_date=models.DateTimeField(default=datetime.now)
    title=models.CharField(max_length=250)
    article_content=models.TextField(default="", null=True, blank=True)
    article_photo=models.ImageField(upload_to='photos/', default="")
    likes=models.ManyToManyField(User, related_name='blog_articles', blank=True)


    def __str__(self):
        return self.title
    
    def total_likes(self):
        return self.likes.count()
    
    def total_commentaries(self):
        return self.commentaries.count()
    
    def is_vertical(self):
        if self.article_photo.width<self.article_photo.height:
            is_vertical=True
        else:
            is_vertical=False
        return is_vertical
    
    def is_square(self):
        if self.article_photo.width==self.article_photo.height:
            is_square=True
        else:
            is_square=False
        return is_square
    

#Pour supprimer l'image quand on supprime billet de blog (Avec décorateur : receiver)
@receiver(pre_delete, sender=Article)
def article_delete(sender, instance, **kwargs):
    instance.article_photo.delete(False)



# COMMENTAIRES
class Commentary(models.Model):
    parent_article=models.ForeignKey(Article, related_name='commentaries', on_delete=models.CASCADE)
    commentary_name = models.ForeignKey(User, related_name='commentaries', null=True, on_delete=models.SET_NULL)
    commentary_body=models.TextField()
    commentary_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        #Essaye d'afficher nom de l'article + user, si user est deleted, affiche "no author"
        try:
            return '%s - %s' % (self.parent_article.title, self.commentary_name)
        except:
            return '%s - no author' % (self.parent_article.title)
        



