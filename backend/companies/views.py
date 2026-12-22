from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from users.models import User

from .models import Company, CompanyMember
from .permissions import IsCompanyAdmin, IsCompanyAdminOrReadOnly
from .serializers import CompanySerializer, CompanyMemberSerializer, CompanyMemberAddSerializer
from .services import create_company


class CompanyListCreateView(generics.ListCreateAPIView):
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser
    ]

    def get_queryset(self):
        user = self.request.user
        company_id=user.company_memberships.values_list("company_id", flat=True)
        return Company.objects.filter(id__in=company_id)

    def perform_create(self, serializer):
        company = create_company(user=self.request.user, company_data=serializer.validated_data)
        serializer.instance = company

class CompanyDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly, IsCompanyAdminOrReadOnly]
    serializer_class = CompanySerializer    
    queryset = Company.objects.all()


class CompanyMemberListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated, IsCompanyAdmin]
    serializer_class = CompanyMemberAddSerializer
    

    def get_company(self):
        company_pk = self.kwargs['pk']
        company = get_object_or_404(Company, pk=company_pk)
        self.check_object_permissions(self.request, company)
        return company

    def get_queryset(self):
        company = self.get_company()
        return CompanyMember.objects.filter(company=company).select_related('user')

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CompanyMemberAddSerializer
        return CompanyMemberSerializer

    def perform_create(self, serializer):
        company = self.get_company()
        serializer.save(company=company)

class CompanyMemberRetrieveDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, IsCompanyAdmin]
    serializer_class = CompanyMemberSerializer

    lookup_field = 'user_id'
    lookup_url_kwarg = 'member_id'


    def get_queryset(self):
        company = get_object_or_404(Company, pk=self.kwargs['pk'])
        return CompanyMember.objects.filter(company=company)

    
