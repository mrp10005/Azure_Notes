# AI Enrichment

## AI Enrichment in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/cognitive-search-concept-intro
* Azure AI Search is available through the Azure portal, REST APIs, and Azure SDKs. 
* In Azure AI Search, AI enrichment refers to integration with Foundry Tools to process content that isn't searchable in its raw form

#### **BELOW IS IMPORTANT**
1. Import: Indexer connects to a data source and pulls content (documents) into the search service
2. Enrich & Index: Covers most of hte AI enrichment pipeline
    1. Enrichment starts when the indexer cracks documents and extracts images and text. The type of processing that occurs next depends on your data and the skills you've added to a skillset.
        * Text content is queued for text and natural language processing.
        * Internally, skills create an enriched document that collects transformations as they occur.
    2. Enriched content is generated during skillset execution and is temporary unless you save it.
    3. To get content into a search index, the indexer must have mapping information for sending enriched content to target field.
        * Field mappings (explicit or implicit) set the data path from source data to a search index
        * Output field mappings set the data path from enriched documents to an index
    4. Indexing is the process wherein raw and enriched content is ingested into the physical data structures of a search index (its files and folders).
5. Output is always a search index that you can query from a client app.
![ai_enrichment_progression](images/ai_enrichment_progression.png "ai_enrichment_progression")

#### Use-cases for built-in skills
* Built-in skills are based on the Foundry Tools APIs: Azure Vision and Azure Language.
* Natural language processing analyzes chunks of text. Skills in this category include Entity Recognition, Sentiment Detection (including opinion mining), and Personal Identifiable Information Detection. With these skills, unstructured text is mapped as searchable and filterable fields in an index.

#### Exploring Content
##### Query a search index
##### Use data exploration tools on a knowledge store
* In Azure Storage, a knowledge store can assume a blob container of JSON documents 


# MIGHT NOT NEED I THINK I HAVE TO CHUNK BECAUSE I'M DOING RAG AND THAT'S IN INDEX
* Configure a vectorizer in a search index
    * https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-configure-vectorizer
        * NOTE: Azure AI Search is available as a REST API
        * In Azure AI Search, a vectorizer converts text or images into vectors during query execution, allowing you to submit plain-text queries against vector fields without computing embeddings yourself.
        * A vectorizer is defined in a search index and assigned to vector fields through a vector profile. **At query time, the vectorizer calls an embedding model to generate a vector from your query input.**
            * Integrated vector embedding in Azure AI Search
                * https://learn.microsoft.com/en-us/azure/search/vector-search-integrated-vectorization
                    * Integrated vector embedding in Azure AI Search
                        * Integrated vectorization is an extension of the indexing and query pipelines in Azure AI Search. It adds the following capabilities:
                            * Vector encoding during indexer-driven indexing
                            * Vector encoding during queries
                        * Using integrated vectorization during indexing
                            * For integrated data chunking and vector conversions, you're taking a dependency on the following components:
                                * An indexer, which retrieves raw data from a supported data source and drives the pipeline engine.
                                * A search index to receive the chunked and vectorized content.
                                    * Search Indexes in Azure AI Search
                                        * https://learn.microsoft.com/en-us/azure/search/search-what-is-an-index
                                            * In Azure AI Search, a search index is your searchable content on a search service, available to the local search engine for indexing, agentic retrieval, full-text search, vector search, hybrid search, and filtered queries.
                                            * An index is defined by a schema that's saved to your search service, with data ingestion following as a second step.
                                            * Indexed content exists on your search service, apart from your primary external data stores.
                                            * Schema of a search index
                                                * In Azure AI Search, indexes contain search documents. Conceptually, a document is a single unit of searchable data in your index.
                                                    * Search Index is like a table and documents are like rows in a table.
                                                        * Ex of what an index schema looks like.
                                                            ![index_schema](images/index_schema.png "index_schema")
                                            * Continuously available
                                                * An index is continuously available and can't be paused or taken offline. Because it's designed for continuous operation, updates to its content and additions to the index itself happen in real time. If a request coincides with a document update, queries might temporarily return incomplete results.
                                * Create a Search Index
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
                                                    
        * To add a vectorizer to an index, use the import wizard or index designer in the Azure portal, Indexes - Create Or Update (REST API), or an Azure SDK package. This article uses REST for illustration.
            * Indexes - Create or Update
                * https://learn.microsoft.com/en-us/rest/api/searchservice/indexes/create-or-update?view=rest-searchservice-2026-04-01&tabs=HTTP
                    * VectorSearch:
                        * Contains configuration options related to vector search.
                    * VectorSearchAlgorithmKind:
                        * The algorithm used for indexing and querying
                            * hnsw: HNSW (Hierarchical Navigable Small World), a type of approximate nearest neighbors algorithm.
                    * VectorSearchAlgorithmMetric: The similarity metric to use for vector comparisons. It is recommended to choose the same similarity metric as the embedding model was trained on.
                        * cosine, euclidean, dotProduct