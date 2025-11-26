from rest_framework.viewsets import ModelViewSet
from .models import Author, Member
from .serializers import AuthorSerializer, MemberSerializer


class AuthorViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class MemberViewSet(ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
