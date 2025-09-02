from django.http import HttpResponse


def example(request, name):
    return HttpResponse(f"Hello, {name}!")
