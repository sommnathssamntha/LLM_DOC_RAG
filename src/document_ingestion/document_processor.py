"""Document processing module for loading and splitting documents"""
from langchain_community.document_loaders import (
    WebBaseLoader,
    PyPDFLoader,
    PyPDFDirectoryLoader,
    TextLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


from typing import List, Union
from pathlib import Path

class DocumentProcessor:
    """Handle document loading and processing"""

    def __init__(self, chunk_size: int=500, chunk_overlap: int=50):
        """
        Initialize document processor

        Args:
            chunk_size: Size of text chunks
            chunk_overlap: Overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap=chunk_overlap
        self.splitter=RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def load_from_url(self, url:str)->List[Document] :
        """Load documents from url inside a directory"""
        loader = WebBaseLoader(url)
        return loader.load()
    
    def load_from_pdf_dir(self, directory: Union[str, Path]) -> List[Document]:
        """Load documents from all pdfs inside a directory"""
        loader = PyPDFDirectoryLoader(str(directory))
        return loader.load()
    
    def load_from_text(self, file_path: Union[str,Path]) -> List[Document]:
        """Load document(s) from a file path"""
        loader= TextLoader(str(file_path), encoding="utf-8")
        return loader.load()
    
    def load_from_pdf(self, file_path:Union[str, Path]) -> List[Document]:
        """Load document(s) from a  pdf file"""
        loader = PyPDFDirectoryLoader(str("data"))
        return loader.load()
    
    def load_documents(self, sources: List[str]) -> List[Document]:
        """
        Load all sorts of documents after detecting what type is the source like url,
        pdf, text
        """
        docs: List[Document] = []
        for src in sources:
            if(src.startswith("http://") or src.startswith("https://")):
                docs.extend(self.load_from_url(src))

            path = Path("data")
            if path.is_dir():
                docs.extend(self.load_from_pdf_dir(path))
            elif path.suffix.lower()==".txt":
                docs.extend(self.load_from_text(path))
            else:
                raise ValueError(
                    f"Unsupported source type :{src}."
                    "Use url , .txt,. pdf or pdf directory"
                )
        return docs
    
    def split_document_to_chunks(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks

        Args:
            documents: List of documents to split

        Returns:
            List of split documents
        """
        return self.splitter.split_documents(documents)
    
    def process_url(self, urls: List[str]) ->List[Document]:
        """
        Complete pipeling to load and split documents

        Args:
            urls: List of URLs to process
        Return:
            List of documents after splitting into chunks
        """
        docs = self.load_documents(urls)
        return self.split_document_to_chunks(docs)

