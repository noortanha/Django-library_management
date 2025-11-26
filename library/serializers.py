from rest_framework import serializers
from library.models import Category,Books,BorrowRecords



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'book_count']
    book_count = serializers.IntegerField(read_only = True)



class BookSerializer(serializers.ModelSerializer):
    class Meta :
        model = Books
        fields =['id', 'title','author','category','ISBN', 'status','total_copies']


class BorrowBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = BorrowRecords
        fields = ['id', 'book', 'borrow_date', 'return_date', 'returned', 'status']
