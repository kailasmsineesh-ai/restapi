from django.shortcuts import render
from rest_framework import viewsets
from .serializers import Bookserializers
from .models import Book



class Bookviewsets(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = Bookserializers