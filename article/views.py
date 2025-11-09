from django.shortcuts import get_object_or_404, render
from django.views.generic import View
from .models import Article  # Assuming the model is named 'Blog'

# Create your views here.
class articleView(View):

    template_name_list = "article/article_list.html"
    
    template_name_detail = "article/article_detail.html"

    def get(self, request, post_id=None):
        
        if post_id:
            # Detail view
            viewed_articles = request.COOKIES.get('viewed_articles').split(',') if request.COOKIES.get('viewed_articles') else []

            article = get_object_or_404(Article, id=post_id)

            if str(post_id) not in viewed_articles:
                print(article)
                article.views += 1
                article.save()
                viewed_articles.append(str(post_id))
                response = render(request, self.template_name_detail, {"article": article})
                response.set_cookie('viewed_articles', ",".join(viewed_articles), max_age=60*60*24*30)  # Cookie expires in 30 days
                return response
            return render(request, self.template_name_detail, {"article": article})
            
        else:
            # List view
            articles = Article.objects.all()
            return render(request, self.template_name_list, {"object_list": articles})