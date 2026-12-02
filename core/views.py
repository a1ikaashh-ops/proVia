from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>Привет! Это мой первый Django-сайт!</h1>")