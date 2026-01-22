
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseNotAllowed

def user(request, userId):
    return HttpResponse(f'This is user {userId}')