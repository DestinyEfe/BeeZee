from django.urls import path
from .views import CompanyListCreateView, CompanyMemberListCreateView, CompanyDetailView, CompanyMemberRetrieveDestroyView

urlpatterns = [
    path('', CompanyListCreateView.as_view(), name='company-list-create'),
    path('<int:pk>/', CompanyDetailView.as_view(), name='company-detail'),
    path('<int:pk>/members/', CompanyMemberListCreateView.as_view(), name='company-read-add-members'),
    # path('<int:pk>/members/<int:member_id>/', CompanyMemberRetrieveDestroyView, name='company-retrieve-delete-members'),

    path('<int:pk>/members/<int:member_id>/', CompanyMemberRetrieveDestroyView.as_view(), name='company-retrieve-delete-members'),
]