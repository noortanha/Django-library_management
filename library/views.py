from django.shortcuts import render
from library.models import Category, Books,BorrowRecords
from django.db.models import Count
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from library.serializers import CategorySerializer, BookSerializer, BorrowBookSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from accounts.models import Author, Member
# Create your views here.


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.annotate(book_count = Count('books')).all()
    serializer_class = CategorySerializer


class BookViewSet(ModelViewSet):
    queryset = Books.objects.all()
    serializer_class= BookSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter]
    #pagination_class
    search_fields = ['title', 'author__name']
    ordering_fields = ['category__name', 'title']


class BorrowRecordsViewSet(ModelViewSet):
    serializer_class= BorrowBookSerializer

    def get_queryset(self):
        member_pk = self.kwargs.get('member_pk')
        if member_pk:
            return BorrowRecords.objects.filter(member_id = member_pk)
        return BorrowRecords.objects.all()
    
    
    


