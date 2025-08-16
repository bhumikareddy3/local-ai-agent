from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

# Load CSV
df = pd.read_csv("realistic_restaurant_reviews.csv")

# Create embeddings
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# Chroma DB location
db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)

if add_documents:
    documents = []  # list to hold Document objects
    ids = []        # list to hold IDs

    for i, row in df.iterrows():
        doc = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={
                "rating": row["Rating"],
                "date": row["Date"]
            }
        )
        documents.append(doc)
        ids.append(str(i))

# Create Chroma vector store
vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

# Add documents if DB is new
if add_documents:
    vector_store.add_documents(documents, ids=ids)

# Create retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd

# Load CSV
df = pd.read_csv("realistic_restaurant_reviews.csv")

# Create embeddings
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# Chroma DB location
db_location = "./chroma_langchain_db"

# Create vector store first
vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

# Check if DB is empty
existing_docs = vector_store.get()
add_documents = len(existing_docs["ids"]) == 0

# Add documents if empty
if add_documents:
    documents = []
    ids = []
    for i, row in df.iterrows():
        doc = Document(
            page_content=f"{row['Title']} {row['Review']}",
            metadata={
                "rating": row["Rating"],
                "date": row["Date"]
            }
        )
        documents.append(doc)
        ids.append(str(i))

    vector_store.add_documents(documents, ids=ids)
    print(f"✅ Added {len(documents)} documents to Chroma DB.")
else:
    print("ℹ️ Chroma DB already contains documents. Skipping addition.")

# Create retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 5})
