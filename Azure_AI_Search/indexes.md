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
    * Create an Index
        * When you're ready to create the index, use a search client that can send the request. You can use the Azure portal or REST APIs for early development and proof-of-concept testing, otherwise it's common to use the Azure SDKs.
    * Document Keys
        * Search index creation has two requirements:
            * index: must have a unique name on the search service
            * document key: unique identifier of a search document, and a search document is a collection of fields that completely describes something
                * Ex: Matters: Search document contains the title, who is being deposed. Matter numbers are unique to the dataset so you'd use those as the document key.
                * string, and it must originate from unique values in the data source that's providing the content to be indexed.
                * In one-to-many indexing for chunked or partitioned data, in which case document keys are generated for each chunk.
                * During incremental indexing, where new and updated content is indexed, incoming documents with new keys are added, while incoming documents with existing keys are either merged or overwritten, depending on whether index fields are null or populated.
            * Schema checklist
                * **If you're indexing from Blob Storage, the metadata storage path is often used as the document key because it uniquely identifies each blob in the container.**
                * Identify the fields in your data source that contribute searchable content in the index.
                    * Searchable nonvector content includes short or long strings that are queried using the full text search engine
                    * Searchable vector content can be images or text (in any language) that exists as a mathematical representation. 
                * Identify which source fields can be used as filters. Numeric content and short text fields, particularly those with repeating values, are good choices. When working with filters, remember:
                    * Filters can be used in vector and nonvector queries, but the filter itself is applied to human-readable (nonvector) fields in your index
                    * Filterable fields can optionally be used in faceted navigation.
                * For vector fields, specify a vector search configuration and the algorithms used for creating navigation paths and filling the embedding space.
                * For nonvector fields, determine whether to use the default analyzer ("analyzer": null) or a different analyzer. Analyzers are used to tokenize text fields during indexing and query execution
            * Configure field definitions
                * The fields collection defines the structure of a search document. All fields have a name, data type, and attributes.
    * Allowed updates on existing indexes
        * Create Index creates the physical data structures (files and inverted indexes) on your search service. Once the index is created, your ability to effect changes using Create or Update Index is contingent upon whether your modifications invalidate those physical structures. Most field attributes can't be changed once the field is created in your index.



## Manage an index in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-how-to-manage-index?tabs=dotnet&pivots=rest
* Usage methods: Azure portal, REST APIs, Azure SDKs

__
__

## Vector indexes in Azure AI Search
* Azure AI Search stores vectors at the field level, allowing vector and nonvector content to coexist within the same search index.
* A search index becomes a vector index when you define vector fields and a vector configuration. To populate vector fields, you can push precomputed embeddings into them or use integrated vectorization, a built-in Azure AI Search capability that generates embeddings during indexing.