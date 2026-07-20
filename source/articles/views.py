from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404

from articles.models import Article
from django.contrib.auth.decorators import login_required

# Create your views here.


def articles(request):
    articles = Article.objects.all()
    context = {'articles': articles}
    return render(request, "index.html", context)


def article(request):
    id = request.GET.get('id')

    if id:
        try:
            article = Article.objects.get(id=int(id))
            context = {'article': article}
            return render(request, "article_view.html", context)
        except Article.DoesNotExist:
            return HttpResponseRedirect("/articles")
    return HttpResponseRedirect("/articles")

def article_create_view(request):
    if request.method == 'GET':
        return render(request, 'article_create.html')
    elif request.method == 'POST':
        Article.objects.create(
            title=request.POST.get("title"),
            content=request.POST.get("content"),
            author=request.POST.get("author"),
        )
        return HttpResponseRedirect("/articles")