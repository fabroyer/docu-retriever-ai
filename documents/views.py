from rest_framework import generics

from .models import Document
from .serializers import DocumentSerializer

from documents.services.pdf_loader import load_pdf
from documents.services.indexing import index

# Handle document listing (GET) and PDF upload (POST).
class DocumentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    # Process the PDF after it has been uploaded.
    def perform_create(self, serializer):
        document = serializer.save(
            status=Document.Status.PROCESSING,
        )

        try:
            # Extract the PDF content.
            pages = load_pdf(document.file.path)

            # Index the extracted content.
            index(pages)

            # Update the document status.
            document.status = Document.Status.INDEXED
            document.save(update_fields=['status'])

        except Exception:
            document.status = Document.Status.FAILED
            document.save(update_fields=['status'])
            raise