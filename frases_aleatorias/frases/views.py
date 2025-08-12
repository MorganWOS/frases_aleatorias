from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from random import choice

frases_list = ["Ana banana", "Even Flowww!", "Quero café!!!!", "Que dia é hoje ?", "Sera q eu consigo?"]


# Create your views here.
@api_view(['GET'])
def frase(request):
    if request.method == 'GET':
        frase = choice(frases_list)
        return Response(frase)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
