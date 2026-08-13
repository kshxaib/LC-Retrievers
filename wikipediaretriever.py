from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(top_k_results=2, lang="en")

# Define your query
query = "the geopolitical history of india and pakistan"

# Get relevant Wikipedia documents
docs = retriever.invoke(query)

print(docs[0])