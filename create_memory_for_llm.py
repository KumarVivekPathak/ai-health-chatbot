from posix import DirEntry
from langchain_community import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core import documents

# step- 1 : create memory
DATA_PATH = "data/"
def load_pdf_files(data):
    loader = DirectoryLoader(data, glob="*.pdf", loader=PyPDFLoader)

    documents = loader.load()
    return documents