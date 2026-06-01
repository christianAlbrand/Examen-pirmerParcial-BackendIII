from django.shortcuts import render
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer
# Create your views here.
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookByAuthorViewSet(viewsets.ModelViewSet):
    serializer_class = BookSerializer
    def get_queryset(self):
        author = self.request.query_params.get('author')
        if author:
            return Book.objects.filter(author__icontains=author)
        return Book.objects.all()
