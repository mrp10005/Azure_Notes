## Quickstart: Vector search
* https://learn.microsoft.com/en-us/azure/search/search-get-started-vector?pivots=rest
* In this quickstart, you use the Azure AI Search REST APIs to create, load, and query a vector index.
* In Azure AI Search, a vector index has an index schema that defines vector and nonvector fields, a vector search configuration for algorithms that create the embedding space, and settings on vector field definitions that are evaluated at query time. Indexes - Create or Update (REST API) creates the vector index.
### Get the endpoint
* Each Azure AI Search service has an endpoint, which is a unique URL that identifies and provides network access to the service. In a later section, you specify this endpoint to connect to your search service programmatically.
1. Create a vector index
    * Before you add content to Azure AI Search, you must create an index to define how the content is stored and structured.
    * This quickstart calls Indexes - Create (REST API) to build a vector index named hotels-vector-quickstart and its physical data structures on your search service.
    * The below accepts:
        * Full-text search (fields with searchable set to true)
        * Vector search (DescriptionVector with vectorSearchProfile)
        * Semantic ranking (semantic configuration)

    ![create_new_index_request](images/create_new_index_request.png "create_new_index_request")

2. Upload documents to the index
* Newly created indexes are empty. To populate an index and make it searchable, you must upload JSON documents that conform to the index schema.
* Content is often pulled from connected data sources and transformed into JSON using indexers.
    * **NOTE: INDEXERS: Search search-indexer-overview in GraphRag.md and it tells you how this actually does it**
* value array represents a hotel and contains fields that match the index schema
* @search.action parameter specifies the operation to perform for each document
* mergeOrUpload, which adds the document if it doesn't exist or updates the document if it does exist.

![upload_document](images/upload_document.png "upload_document")

3. Query the Index
* **NOTE: Filters and semantic ranking apply to textual content only, not vectors.**
* Single vector search with a filter
    * In Azure AI Search, filters apply to nonvector fields in an index. The ### Run a vector query with a filter request filters on the Tags field to filter out any hotels that don't provide free Wi-Fi
* Another example is Semantic hybrid search which uses semantic ranking which reranks results based on language understanding but I'm not going to use that