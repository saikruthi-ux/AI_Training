
import json
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

# Step 1: Load FAQ data from JSON
with open("data/faqs.json", "r") as file:
    faqs = json.load(file)

print("Total FAQs loaded:", len(faqs))


# Step 2: Initialize ChromaDB
client = chromadb.PersistentClient(path="chroma_db")

print("ChromaDB initialized successfully!")


# Step 3: Create an embedding function
embedding_function = DefaultEmbeddingFunction()

print("Embedding function initialized!")


# Step 4: Create a collection
collection = client.get_or_create_collection(
    name="shopping_faqs",
    embedding_function=embedding_function
)

print("Collection created successfully!")


# Step 5: Prepare FAQ data
documents = []
ids = []
metadatas = []

for faq in faqs:

    # Combine question and answer
    text = (
        "Question: " + faq["question"] +
        "\nAnswer: " + faq["answer"]
    )

    documents.append(text)

    ids.append(str(faq["id"]))

    metadatas.append({
        "category": faq["category"],
        "question": faq["question"]
    })


# Step 6: Add FAQs to ChromaDB
collection.upsert(
    ids=ids,
    documents=documents,
    metadatas=metadatas
)

print("FAQs successfully added to ChromaDB!")


# Step 7: Verify stored records
print("Total records in database:", collection.count())
