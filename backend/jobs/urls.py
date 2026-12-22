from django.urls import path

from .views import ListAllJobsView, JobRetrieveView

urlpatterns = [
    path('', ListAllJobsView.as_view(), name='list-all-jobs'),
    path('<int:pk>/', JobRetrieveView.as_view(), name='job-detail')
]