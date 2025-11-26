from django.urls import path, include
from rest_framework_nested import routers
from library.views import BookViewSet, CategoryViewSet, BorrowRecordsViewSet
from accounts.views import AuthorViewSet, MemberViewSet


router = routers.DefaultRouter()
router.register('books', BookViewSet, basename='books')
router.register('categories', CategoryViewSet, basename='categories')
router.register('borrow_records', BorrowRecordsViewSet, basename='borrowrecords')
router.register('members',MemberViewSet, basename='members')
router.register('authors',AuthorViewSet, basename='authors')


#category--->books
category_router = routers.NestedDefaultRouter(router, 'categories',lookup = 'category')
category_router.register('books', BookViewSet, basename='category-books')

#member--->borrowbooks
member_router = routers.NestedDefaultRouter(router,'members', lookup = 'member')
member_router.register('borrowrecords', BorrowRecordsViewSet, basename='member-borrowrecords')

#author-->books
author_router = routers.NestedDefaultRouter(router, 'authors', lookup='author')
author_router.register('books', BookViewSet, basename='author-books')



urlpatterns = [
    path('', include(router.urls)),
    path('', include(category_router.urls)),
    path('', include(member_router.urls)),
]