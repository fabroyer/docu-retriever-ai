from django.urls import path
from .views import DocumentListCreateAPIView

urlpatterns = [
    path(
        '', # The URL prefix is defined in the main urls.py file
        DocumentListCreateAPIView.as_view(), # Convert the view into a function
        name='document_list_create',
    ),
]