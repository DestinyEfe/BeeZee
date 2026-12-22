from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from companies.models import Company, CompanyMember
from .permissions import CanPostCompanyJob, CanUpdateDestroyCompanyJob
from .models import Job
from .serializers import JobSerializer

class ListAllJobsView(generics.ListAPIView):
    serializer_class = JobSerializer
    queryset = Job.objects.all()

class JobRetrieveView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly, CanUpdateDestroyCompanyJob]
    serializer_class = JobSerializer
    queryset = Job.objects.all()

class CompanyJobListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly, CanPostCompanyJob]
    serializer_class = JobSerializer

    def get_company(self):
        pk = self.kwargs['pk']
        company = get_object_or_404(Company, pk=pk)
        return company
    
    def get_queryset(self):
        company_jobs = Job.objects.filter(company=self.get_company())
        return company_jobs

    def perform_create(self, serializer):
        user = self.request.user
        member = CompanyMember.objects.filter(user=user, company=self.get_company()).first()
        serializer.save(company=self.get_company(), created_by=member)

