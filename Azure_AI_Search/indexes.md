## Indexes
* https://learn.microsoft.com/en-us/rest/api/searchservice/indexes?view=rest-searchservice-2026-04-01
    * main page lists the operations:
        * Analyze: Shows how an analyzer breaks text into tokens
        * Create: Creates a new search index
            * https://learn.microsoft.com/en-us/rest/api/searchservice/indexes/create?view=rest-searchservice-2026-04-01&tabs=HTTP
        * Create or Update: Creates a new search index or updates an index if it already exists
        * Delete: Deletes a search index and all the documents it contains. This operation is permanent, with no recovery option. 
        * Get: Retrieves an index definition
        * Get statistics: Returns statistics for the given index, including a document count and storage usage.
        * List: Lists all indexes available for a search service
        * List with Selected Properties: Lists all indexes available for a search service

## Search indexes in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-what-is-an-index
* In Azure AI Search, a search index is your searchable content on a search service, available to the local search engine for indexing, agentic retrieval, full-text search, vector search, hybrid search, and filtered queries.
* An index is defined by a schema that's saved to your search service, with data ingestion following as a second step.
    * Indexed content exists on your search service, apart from your primary external data stores.
### Schema of a search index
* In Azure AI Search, indexes contain search documents. Conceptually, a document is a single unit of searchable data in your index.
    * Search Index is like a table and documents are like rows in a table.
        * Ex of what an index schema looks like.
            ![index_schema](../RAG_Notes/images/index_schema.png "index_schema")
#### Field definitions
* Each field has a name, data type, and attributes that determine usage at query time.
* A search document is defined by the fields collection in the body of Create Index request.
* You need fields for document identification (keys), storing searchable text, and fields for supporting filters, facets, and sorting
#### Field attributes
* Field attributes determine how a field is used, such as whether it's used in full text search, faceted navigation, sort operations, and so forth
* String fields are often marked as searchable and retrievable.
* Fields used to narrow or order search results are marked as sortable, filterable, and facetable.
* Searchable: Full-text or vector searchable. Text fields are subject to lexical analysis such as word-breaking during indexing.
* Filterable: Given the string "sunny day", $filter=f eq 'sunny' finds no matches, but $filter=f eq 'sunny day' succeeds.
* Sortable: By default the system sorts by a search score, but you can configure an explicit sort based on fields in the documents
* Facetable: Typically used in a presentation of search results that includes a hit count by category (for example, hotels in a specific city). 
* Key: Unique identifier for documents within the index.
* Retrievable: Indicates whether the field can be returned as part of a document in search results.
#### Physical Structure and Size
* **NOTE: Microsoft manages the infrastructure and physical data structures stored with your search service.**
* **You can monitor index size on the Search management > Indexes page in the Azure portal.**
* retrievable doesn't bloat your index, but filterable, sortable, and facetable consume more storage for storing non-tokenized text.

### Continuously available
* An index is continuously available and can't be paused or taken offline. Because it's designed for continuous operation, updates to its content and additions to the index itself happen in real time. If a request coincides with a document update, queries might temporarily return incomplete results.

### Create a Search Index
* https://learn.microsoft.com/en-us/azure/search/search-how-to-create-search-index?tabs=index-rest
* In this article, learn the steps for defining a schema for a search index and pushing it to a search service. Creating an index establishes the physical data structures on your search service. Once the index exists, load the index as a separate task.
* Can be done throug Azure portal, rest apis or azure sdks
#### Create an Index
* When you're ready to create the index, use a search client that can send the request. You can use the Azure portal or REST APIs for early development and proof-of-concept testing, otherwise it's common to use the Azure SDKs.
#### Document Keys
* Search index creation has two requirements:
    * index: must have a unique name on the search service
    * document key: unique identifier of a search document, and a search document is a collection of fields that completely describes something
        * Ex: Matters: Search document contains the title, who is being deposed. Matter numbers are unique to the dataset so you'd use those as the document key.
        * string, and it must originate from unique values in the data source that's providing the content to be indexed.
        * In one-to-many indexing for chunked or partitioned data, in which case document keys are generated for each chunk.
        * During incremental indexing, where new and updated content is indexed, incoming documents with new keys are added, while incoming documents with existing keys are either merged or overwritten, depending on whether index fields are null or populated.
#### Schema checklist
1. Correct naming conventions
2. Supported data types. Ex: numeric content is filterable but not full text searchable.
    * The most common data type is Edm.String for searchable text, which is tokenized and queried using the full text search engine. 
    * The most common data type for a vector field is Edm.Single but you can use other types as well.
3. Provide a description of the index, 4,000 character maximum. This human-readable text is invaluable when a system must access several indexes and make a decision based on the description.
4. document key: **If you're indexing from Blob Storage, the metadata storage path is often used as the document key because it uniquely identifies each blob in the container.**
5. Identify the fields in your data source that contribute searchable content in the index.
    * Searchable nonvector content includes short or long strings that are queried using the full text search engine
    * Searchable vector content can be images or text (in any language) that exists as a mathematical representation. 
6. Identify which source fields can be used as filters. Numeric content and short text fields, particularly those with repeating values, are good choices. When working with filters, remember:
    * Filters can be used in vector and nonvector queries, but the filter itself is applied to human-readable (nonvector) fields in your index
    * Filterable fields can optionally be used in faceted navigation.
7. For vector fields, specify a vector search configuration and the algorithms used for creating navigation paths and filling the embedding space.
8. For nonvector fields, determine whether to use the default analyzer ("analyzer": null) or a different analyzer. Analyzers are used to tokenize text fields during indexing and query execution
#### Configure field definitions
* The fields collection defines the structure of a search document. All fields have a name, data type, and attributes.
* Edm.String: Searchable, Retrievable, Filterable, Facetable, Sortable, Stored
* Edm.Int32: Not searchable but are: Retrievable, Filterable, Facetable, Sortable, Stored
* Edm.DateTimeOffset: Not searchable but are: Retrievable, Filterable, Facetable, Sortable, Stored
#### Allowed updates on existing indexes
* Create Index creates the physical data structures (files and inverted indexes) on your search service. Once the index is created, your ability to effect changes using Create or Update Index is contingent upon whether your modifications invalidate those physical structures. Most field attributes can't be changed once the field is created in your index.



## Manage an index in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-how-to-manage-index?tabs=dotnet&pivots=rest
* Usage methods: Azure portal, REST APIs, Azure SDKs

__
__

## Vector indexes in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/vector-store
* Azure AI Search stores vectors at the field level, allowing vector and nonvector content to coexist within the same search index.
* A search index becomes a vector index when you define vector fields and a vector configuration. To populate vector fields, you can push precomputed embeddings into them or use integrated vectorization, a built-in Azure AI Search capability that generates embeddings during indexing.
* **At query time**, the vector fields in your index enable similarity search, where the system retrieves documents whose vectors are most similar to the vector query. You can use vector search for similarity matching alone or hybrid search for a combination of similarity and keyword matching.
#### Vector retrieval patterns
* Generative search. Language models use data from Azure AI Search to respond to user queries. An orchestration layer typically coordinates prompts and maintains context, feeding search results into chat models like GPT. This pattern is based on the retrieval-augmented generation (RAG) architecture, where the search index provides grounding data.
#### Schema of a vector index
##### Basic vector field configuration
* Vector fields must be searchable and retrievable, but they can't be filterable, facetable, or sortable. They also can't have analyzers, normalizers, or synonym map assignments.
* The dimensions property must be set to the number of embeddings generated by the embedding model
#### Fields collection for basic vector workloads
* Solutions that push search results directly to client apps should have nonvector content.
#### Schema for generative search
* If you're designing vector storage for RAG and chat-style apps, you can create two indexes:
    * One for static content that you indexed and vectorized.
    * One for conversations that can be used in prompt flows.

![vector_storage_indexes](images/vector_storage_indexes.png "vector_storage_indexes")

![conversations](images/conversations.png "conversations")

* **The following screenshot shows search results for conversations in Search explorer:**

![conversations_2](images/conversations_2.png "conversations_2")

#### Physical structure and size
* Remember: MSFT manages the infrastructure and physical data storage stored with your search service
* The size and substance of an index are determined by the:
    * Quantity and composition of documents
    * Attributes on individual fields. For example, more storage is required for filterable fields.
    * Index configuration, including the vector configuration that specifies how the internal navigation structures are created. You can choose HNSW or exhaustive KNN for similarity search.
* **To help you stay under the limits, vector usage is tracked and reported separately in the Azure portal and programmatically through service and index statistics.**
* The following screenshot shows an S1 service configured with one partition and one replica. This service has 24 small indexes, each with an average of one vector field consisting of 1,536 embeddings. The second tile shows the quota and usage for vector indexes. Because a vector index is an internal data structure created for each vector field, storage for vector indexes is always a fraction of the overall storage used by the index. Nonvector fields and other data structures consume the rest.

![vector_storage_azure_portal](images/vector_storage_azure_portal.png "vector_storage_azure_portal")

## Create a Vector index in Azure AI Search
* Can be done throug Azure portal, rest apis or azure sdks
* In Azure AI Search, you can store and query vectors in a search index. A vector index is defined by an index schema that has vector fields, nonvector fields, and a vector configuration section.
* Creating a vector index implicitly creates an embedding space that serves as the corpus for vector queries. The embedding space consists of all vector fields populated with embeddings from the same embedding model. At query time, the system compares the vector query to the indexed vectors and returns results based on semantic similarity.