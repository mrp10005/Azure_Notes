# Azure AI Search
## Azure AI Search Frequently Asked Questions
* https://learn.microsoft.com/en-us/azure/search/search-what-is-azure-search?tabs=indexing%2Cquickstarts
#### What is Azure AI Search?
* Azure AI Search provides a dedicated search engine and persistent storage of your searchable content for agentic, full-text, and vector search scenarios. It also includes optional integrated AI to extract text and structure from raw content and to chunk and vectorize content for vector search.
#### What does "indexing" mean in Azure AI Search?
* It refers to the ingestion, parsing, and storing of textual content and tokens that populate a search index. Indexing creates inverted indexes and other physical data structures that support information retrieval.
* **It creates vector indexes if the schema includes vector fields.**
#### What is vector search?
* Technique that finds the most similar documents by comparing their vector representations. 
* When a user performs a search, the query is summarized into a vector representation, and the vector search engine identifies the most similar documents. To improve efficiency on large databases, vector search often provides the Approximate Nearest Neighbors (ANN) for a query vector.
#### Does Azure AI Search support vector search?
* Azure AI Search supports vector indexing and retrieval. It can chunk and vectorize query strings and content if you use integrated vectorization, which takes a dependency on indexers and skillsets.
#### How does vector search work in Azure AI Search?
* With standalone vector search, you first use an embedding model to transform content into a vector representation within an embedding space. You can then provide these vectors in a document payload to the search index for indexing. To serve search requests, you use the same embedding model to transform the search query into a vector representation, and vector search finds the most similar vectors and return the corresponding documents.
* In Azure AI Search, you can index vector data as fields in documents alongside textual and other types of content. There are multiple data types for vector fields.
#### How do I enable vector search on a search index?
* Add one or more vector fields to a field collection.
* Add a "vectorSearch" section to the index schema specifying the configuration used by vector search fields, including the parameters of the ANN algorithm used, like HNSW.
#### Where does query execution occur?
* Queries execute over a single search index that's hosted on your search service. You can't join multiple indexes to search content in two or more indexes, but you can query same-name indexes in multiple search services
#### Can I control access to search results based on user identity?
* You can if you implement a solution that associates documents with a user identity. Typically, users who are authorized to run your application are also authorized to see all search results. 
* Azure AI Search doesn't have built-in support for row-level or document-level permissions, but you can implement security filters as a workaround. 
* Security filters for trimming results in Azure AI Search
    * https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search
#### Can I control access to operations based on user identity?
* Yes. You can use role-based authorization for data plane operations over content.