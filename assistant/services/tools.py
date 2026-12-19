"""Tools for retrieving information about indexed documents."""

from pathlib import Path

from langchain_core.tools import tool
from langchain_chroma import Chroma

from assistant.services.retrieval import (
    PERSIST_DIRECTORY,
    COLLECTION_NAME,
)
from test_indexing import vector_store


@tool
def get_document_info() -> str:
    """Retrieve information about indexed PDF documents"""

    # Connect to the existing ChromaDB collection
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=PERSIST_DIRECTORY,
    )

    # Retrieve metadata from the chunks or an empty list.
    results = vector_store.get(include=["metadatas"])
    metadatas = results.get("metadatas") or []

    # Extract unique document sources from the metadata (the file path of each chunk's original document).
    sources = {
        metadata["source"]
        for metadata in metadatas
        if metadata and metadata.get("source")
    }

    if not sources:
        return "No indexed documents found"

    # Extract sorted filenames.
    filenames = sorted({Path(source).name for source in sources})

    document_list = "\n".join(f"- {filename}" for filename in filenames)

    return (
        f"Number of indexed documents: {len(sources)}\n"
        f"Documents names:\n{document_list}"
    )
