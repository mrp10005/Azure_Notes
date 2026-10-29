# For graph rag
## Note: This isn't actually graphrag but I can say this is how we did it
#### NOTE:
* You can store vector data in Azure Blob Storage by serializing the vectors into a file format (e.g., JSON, Parquet, CSV) and uploading them as blobs, then optionally using Azure AI Search or other tools to create a vector store from those files
1. Prepare your vector data
    * Store each vector as a structured record (e.g., JSON object with metadata + vector array).
    * For large datasets, consider binary formats like Parquet for efficiency
* https://learn.microsoft.com/en-us/answers/questions/2155222/can-i-use-azure-blob-files-to-create-a-vector-stor
2. Upload to Azure Blob Storage
    * Use the Azure CLI, Python SDK, or Azure Storage Explorer to upload each record as a blob file.
3. (Optional) Create a vector store
    * Use the Azure AI Search service to create a vector store from the blobs. You can do this by using the Create Index REST API or an equivalent Azure SDK method. The vector store will be created in a search index.
    * Manage Vector Store: Once the vector store is created, you can manage it using Azure AI Search. This includes adding, updating, and deleting files from the vector store.
    * AI Search Vector Store:
        * Used for semantic search over large datasets.
        * Requires indexing data in Azure AI Search, where embeddings are created and stored.
        * Works with vector search queries to retrieve relevant results.
4. Lifecycle Management: You can create a rule-based policy to delete blobs after a specified period. This helps in keeping the number of files uploaded low and ensures data privacy and security.
5. Retrieval and querying
    * For direct access, download blobs and parse the vector data in your application.
    * For AI-powered search, use Azure AI Search’s vector search capabilities on the same data

# End
___

# **Azure Search Classic RAG**
## This is probably really good and probably has everything I need
* https://github.com/Azure-Samples/azure-search-classic-rag/tree/main
# **End Azure Search Classic RAG**

# 10/24/2026: How I'd actually solve it
# NTOE: I definitely need to use azure ai search
1. Upload PDFs
    * https://www.youtube.com/watch?v=sEImMaovc1Q
        * Two azure storage accounts (us-east and us-west)
            * Storage Browsers: This is where things are stored
                * Blob Container: Simplest version of being able to use storage
                    * We can add a container
                    * Used for anything - structured, semi or unstructured
                    * You could upload a sql file, .png file too
    * https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/document-indexer
        * Under requirements:
            * Azure Blob Storage:
                * Documents to be indexed must be stored in a container, or inserted in the future.
2. OCR
    * https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/document-indexer
        * Under 3. Choose a starting template
            * "Doc ingestion from Azure Blob Storage using Azure Document Intelligence OCR into Azure Cosmos DB"
3. Clean Data
    * https://learn.microsoft.com/en-us/azure/foundry/openai/tutorials/embeddings?tabs=command-line
        * Next we'll perform some light data cleaning by removing redundant whitespace and cleaning up the punctuation to prepare the data for tokenization
4. Chunk and Chunk Enrichment: NOTE: Here I am uploading data to blob, Creating an index, datasource, skillset and indexer on Azure AI Search, chunking, enriching and saving vectors and non-vector in Azure AI Search
    * https://learn.microsoft.com/en-us/azure/search/search-indexer-overview
        * I'm not going to say we did this because it's so much work
            1. Document Cracking: Opening files and extracting content
            2. Field Mappings: An indexer extracts text from a source field and sends it to a destination field in an index or knowledge store. Field mapping occurs after document cracking, but before transformations, when the indexer is reading from the source documents. When you define a field mapping, the value of the source field is sent as-is to the destination field with no modifications. Associate the content of source field to a destination field in a search index
            3. Skillset Execution: Skillsets can also add natural language processing. For example, you can add text translation or key phrase extraction.
            4. Output field mappings: Output field mappings associate the content of an internal enriched document (skill outputs) to destination fields in the index. Unlike field mappings, which are considered optional, an output field mapping is required for any transformed content that should be in the index.
            * https://learn.microsoft.com/en-us/azure/search/search-get-started-skillset
                * The indexer automates the process of extracting content from your data source, loading the index, and driving skillset execution.
    * Chunking:
        * https://learn.microsoft.com/en-us/azure/search/cognitive-search-skill-textsplit
            * This shows how to do the chunking
        * Output field mappings
        * index projections
            * https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections?tabs=rest-create-index%2Crest-create-index-projection
                * The intent of an index projection is to control whether elements of the parent document, such as a file name or creation date:
                    1. Repeat for each child (chunk) in a single index
                    2. Are indexed as standalone search documents in the same index
                    3. Ingested into separate indexes
                * We recommend repeating parent fields in a single index because having different document shapes or splitting content into two indexes can be difficult to query, especially in classic search where index joins aren't supported.
                * In Azure AI Search, chunking is performed by skills and thus depends on indexers. To define an index projection, specify it in a skillset.
                * Prereqs
                    1. Azure AI Search
                    2. Indexer-based indexing pipeline
                        * https://learn.microsoft.com/en-us/azure/search/search-indexer-overview
                            * An indexer in Azure AI Search is a crawler that extracts textual data from cloud data sources and populates a search index using field-to-field mappings between source data and a search index. This approach is sometimes referred to as a 'pull model' because the search service pulls data in without you having to write any code that adds data to an index.
                            * Indexers also drive skillset execution and AI enrichment, where you can configure skills to integrate extra processing of content en route to an index. A few examples are OCR over image files, text split skill for data chunking, and calling embedding models to generate vectors for vector search.
                            * Indexers target supported data sources. An indexer configuration specifies a data source (origin) and a search index (destination). Several sources, such as Azure Blob Storage, have more indexer configuration properties specific to that content type.
                            * You can run indexers on demand
                            * Indexer scenarios and use cases
                                * **I'm using S
                                * Tutorial: Index from multiple data sources using the .NET SDK
                                    * https://learn.microsoft.com/en-us/azure/search/tutorial-multiple-data-sources
                                        * **This shows how to pull data from blob storage and cosmos db and populate the same indexer with the data. You just need to have the same ID (for me MatterName) for the indexer to merge the two. So for me it's PDFs in Blob Storage the indexer is pulling data from to save the data and embeddings in Azure Cosmos DB**
                                        * Azure AI Search supports importing, analyzing, and indexing data from multiple data sources into a single consolidated search index.
                                        * This C# tutorial uses the Azure.Search.Documents client library in the Azure SDK for .NET to index sample hotel data from an Azure Cosmos DB instance. You then merge the data with hotel room details drawn from Azure Blob Storage documents. The result is a combined hotel search index containing hotel documents, with rooms as complex data types.
                                        * This tutorial uses Azure.Search.Documents to create and run multiple indexers. You upload sample data to two Azure data sources and configure an indexer that pulls from both sources to populate a single search index. The two data sets must have a value in common to support the merge. In this tutorial, that field is an ID. As long as there's a field in common to support the mapping, an indexer can merge data from disparate resources: structured data from Azure SQL, unstructured data from Blob Storage, or any combination of supported data sources on Azure.
                                        * **COSMOS DB**
                                            * **THIS IS IMPORTANT**
                                            * NOTE: Here they're manually loading data
                                            1. Go to your Azure Cosmos DB account in the Azure portal
                                            2. From the left pane, select Data Explorer.
                                            3. Select New Container > New Database.
                                            4. Enter matter-db for the name. Accept the default values for the remaining settings.
                                            5. Create a container that targets the database you previously created. Enter mattters for the container name and /MatterName for the partition key.
                                        * Azure blob storage
                                            1. Go to your Azure Storage account in the Azure portal
                                            2. From the left pane, select Data storage > Containers.
                                            3. Create a blob container named hotel-rooms to store the sample hotel room JSON files. You can set the access level to any valid value.
                                            4. They then manually uploaded json files
                                            5. Make a note of the account name and a connection string. You need both values for appsettings.json in a later step.
                                        * Azure AI Search
                                            * Copy an admin key and URL for Azure AI Search
                                        * Map key fields
                                            * Merging content requires that both data streams are targeting the same documents in the search index.
                                            * In Azure AI Search, the key field uniquely identifies each document. Every search index must have exactly one key field. 
                                        * The code, which I'm not going to show because it's in C#
                                            * Creates a new data source and an indexer that maps Azure Cosmos DB data to index fields. These are both objects in Azure AI Search.
                                            * Runs the indexer to load hotel data from Azure Cosmos DB.
                                            * Creates a second data source and an indexer that maps JSON blob data to index fields.
                                            * Runs the second indexer to load hotel room data from Blob Storage.
                                        * Create an Index
                                            * This sample program uses CreateIndexAsync to define and create an Azure AI Search index
                                        * Create Azure Cosmos DB data source and indexer
                                            * After the Azure Cosmos DB indexer runs, the search index contains a full set of sample hotel documents. 
                                        * Search
                                            * After you run the program, you can explore the populated search index using Search explorer in the Azure portal.
                    3. Supported data source having content that you want to chunk
                        * https://learn.microsoft.com/en-us/azure/search/search-indexer-overview#supported-data-sources
                            * Azure Blob Storage and Azure Cosmso DB are listed
                    4. A skill that chunks content, such as the Text Split Skill
                        * **NOTE: This allows you to chunk and index your data with Azure AI Search**
                            * **The jupyternotebook example is**
                                1. **uploading a pdf to a blob container**
                                2. **Creates an index, datasource, skillset and indexer on Azure AI Search**
                                * **The skillset includes a text split skill that chunks the data and calls the embedding model on Azure OpenAI.**
                                * **Vector and non-vector chunks are indexed in Azure AI Search.**
                        * Test Split Skill
                            * https://learn.microsoft.com/en-us/azure/search/cognitive-search-skill-textsplit
                                * The Text Split skill breaks text into chunks of text
                                * Can be used as a REST API 
                        * Chunk large documents for RAG and vector search in Azure AI Search
                            * https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents
                                * Common Chunking Techniques
                                    * Ex: Fixed-size Chunks: Text Split Skill (splitting by pages (defined by character length))
                                * Content overlap considerations
                                    * When you chunk data based on fixed size, overlapping a small amount of text between chunks can help maintain continuity and context. We recommend starting with a chunk size of 512 tokens (approximately 2,000 characters) and an initial overlap of 25%, which equals 128 tokens. This overlap ensures smoother transitions between chunks without excessive duplication.
                                * How chunking fits into the workflow
                                    * If you have large documents, insert a chunking step into indexing and query workflows that breaks up large text.  When using integrated vectorization, a default chunking strategy using the Text Split skill is common. You can also apply a custom chunking strategy using a custom skill.
                                * Chunking Example
                                    * Text split Skill
                                        * pages (default). Chunks are made up of multiple sentences.
                                        maximumPageLength defines the maximum number of characters or tokens in each chunk. 
                                        * pageOverlapLength defines how many characters from the end of the previous page are included at the start of the next page.
                                        * https://github.com/Azure/azure-search-vector-samples/blob/main/demo-python/code/data-chunking/textsplit-data-chunking-example.ipynb
                                            1. Upload sample PDF for chunking. They create a blob container on Azure Storage and load a single large PDF into the container
                                            2. Create the index and run the indexer
                                                * This step creates an index, data source, skillset, and indexer on Azure AI Search. The skillset includes a text split skill that chunks the data and calls the embedding model on Azure OpenAI. Vector and non-vector chunks are indexed in Azure AI Search.

                                                ![textsplit_data_chunking_example](images/textsplit_data_chunking_example.png "textsplit_data_chunking_example")
                                                

        * Skillsets
            * https://learn.microsoft.com/en-us/azure/search/cognitive-search-working-with-skillsets
                * Skillsets are: chunking, embedding, extracting entities, for example

5. Formulate embeddings
* **NOTE: When working with large embedding projects you can alternatively pass the model an array of inputs to embed rather than one input at a time. When you pass the model an array of inputs the max number of input items per call to the embedding endpoint is 2048.**
    * https://learn.microsoft.com/en-us/azure/foundry/openai/tutorials/embeddings?tabs=command-line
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
6. Store embeddings to vector database
    * https://github.com/AzureCosmosDB/cosmos-embeddings-generator/blob/main/python/function_app.py
        * This code uses Azure Functions
            * cosmos_embedding_generator()
                * This function listens for changes to new or existing CosmosDb documents/items, and updates them in place with vector embeddings.
            * is_document_new_or_modified()
                * Checks hash for new documents and only embeds the new docs or does nothing if no new docs or embeds all if all new docs
            * get_embeddings()
                * response = OPENAI_CLIENT.embeddings.create(input = input_text,dimensions = OPENAI_DIMENSIONS,model = OPENAI_DEPLOYMENT_NAME)
                * return response.model_dump()['data][0]['embedding']
    * Create an indexer in Azure AI Search
        * https://learn.microsoft.com/en-us/azure/search/search-how-to-create-indexers?tabs=portal
            * Skills-based indexing: Extends indexing through built-in or custom skills that generate new searchable content. For example, you can add integrated machine learning for analysis over images and unstructured text, extracting or inferring text and structure. You can also use skills to chunk and vectorize content from text and images. Skills-based indexing generates new content that doesn't exist in your external data source. New content becomes part of your index when you add fields to the index schema that accept incoming data.
7. RAG information retrieval
    * HNSW --> Vector Search
    * Search Types: Vector, full text search, hybrid
    * re-ranking
    * Evaluate results: precision@k, recall@k
    * Convert User query to embedding
        * I think I can just do this: 
            * https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/embeddings?tabs=console
                * You can just take the query, and convert it to an embedding using the same embedding model
8. re-rank
* Quickstart: Semantic ranking
    * https://learn.microsoft.com/en-us/azure/search/search-get-started-semantic?pivots=rest

### OCR on PDFs
* 
### To put data into Cosmos DB as **embeddings**
* Cosmos DB and Azure Functions Embedding Generator
    * **NOTE: This is run once the OCR is run on the PDFs**
    * https://github.com/AzureCosmosDB/cosmos-embeddings-generator/tree/main
        * https://github.com/AzureCosmosDB/cosmos-embeddings-generator/blob/main/python/function_app.py
            * This uses Azure Functions
            * cosmos_embedding_generator()
                * This function listens for changes to new or existing CosmosDb documents/items, and updates them in place with vector embeddings.
            * is_document_new_or_modified()
                * Checks hash for new documents and only embeds the new docs or does nothing if no new docs or embeds all if all new docs
            * get_embeddings()
                * response = OPENAI_CLIENT.embeddings.create(input = input_text,dimensions = OPENAI_DIMENSIONS,model = OPENAI_DEPLOYMENT_NAME)
                * return response.model_dump()['data][0]['embedding']

# End How I'd actually solve it (currently not in order)
___

# Good workflow
* https://towardsdev.com/building-a-rag-search-app-with-gcp-bigquery-and-streamlit-a669e01741d1
* https://github.com/jason202005/rag-gcp-streamlit/blob/main/app.py
good_workflow
___
# Is this in How I'd actually solve it (currently not in order): Yes
### Database: I think I can say that that coding part used the azure functions.
#### Cosmos DB and Azure Functions Embedding Generator
* Cosmos DB & Azure Functions Embedding Generator
    * https://github.com/AzureCosmosDB/cosmos-embeddings-generator/tree/main
        * You can clearly create embeddings
            * https://github.com/AzureCosmosDB/cosmos-embeddings-generator/blob/main/python/function_app.py
                * This uses Azure Functions
                * cosmos_embedding_generator()
                    * This function listens for changes to new or existing CosmosDb documents/items, and updates them in place with vector embeddings.
                * is_document_new_or_modified()
                    * Checks hash for new documents and only embeds the new docs or does nothing if no new docs or embeds all if all new docs
                * get_embeddings()
                    * response = OPENAI_CLIENT.embeddings.create(input = input_text,dimensions = OPENAI_DIMENSIONS,model = OPENAI_DEPLOYMENT_NAME)
                    * return response.model_dump()['data][0]['embedding']
## End: Database: I think I can say that that coding part used the azure functions.
___

## Document Indexer for Azure Cosmos DB (preview)
* https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/document-indexer
    * Document Indexer extracts text data from documents (PDFs, images, Microsoft Office documents, markdown, and plain text), then chunks the text, generates vector embeddings using Azure OpenAI, and writes the structured output to your Azure Cosmos DB container. This enables fast search experiences using full-text, vector, and hybrid search in Azure Cosmos DB.
    * There are four templates available index documents from
        * Azure Blob Storage using simple text parsing
        * Azure Blob Storage using Azure Document Intelligence for OCR
        * Microsoft SharePoint using simple text parsing
        * Microsoft from SharePoint using Azure Document Intelligence for OCR
    * Requirments
        * Before using the Document Indexer, make sure the following resources are created and configured in your Azure subscription:
            1. Logic Apps Standard Resource: Required to host and run the workflow.
            2. Azure Cosmos DB for NoSQL Account:
                1. A database and container must be created.
                2. The Vector Search feature must be enabled for the account.
                3. A vector index must be defined on the target container.
            3. Azure OpenAI Resource
                * An embedding model such as text-embedding-3-large must be deployed and accessible.
            4. Azure Blob Storage
                * Documents to be indexed must be stored in a container, or inserted in the future.
            5. Azure Document Intelligence in Foundry Tools (optional):
                * Used to extract structured text from complex file types such as scanned PDFs or images.
    * Document Indexer Template
        **1. Doc Ingestion from Azure Blob Storage using Azure Document Intelligence OCR into Azure Cosmso DB**
            * My resume says Azure Blob Storage
        2. Doc Ingestion from SharePoint using Azure Document Intelligence OCR into Azure Cosmos DB
        3. Doc Ingestion from Azure Blob Storage into Azure Cosmsos DB
        4. Doc Ingestion from SharePoint into Azure Cosmos DB.
### Document Intelligence
* https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview?view=doc-intel-4.0.0
    * I'm going to say we used a Read model: It extracts printed and handwritten text.
    * Document Intelligence Read Model:
        * [Document Intelligence read model](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/read?view=doc-intel-4.0.0&tabs=sample-code)
            * Document Intelligence Read Optical Character Recognition (OCR) model extracts print and handwritten text from PDF documents and scanned images. It also includes support for extracting text from Microsoft Word, Excel, PowerPoint, and HTML documents. It detects paragraphs, text lines, words, locations, and languages.
            * The searchable PDF capability enables you to convert an analog PDF, such as scanned-image PDF files, to a PDF with embedded text.
                * These aren't scanned images, they're actual PDFs
        * There is a REST API (also a python sdk but this is probably easier)
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/quickstarts/get-started-sdks-rest-api?view=doc-intel-4.0.0&preserve-view=true&pivots=programming-language-rest-api
            * Prereqs
                *  Once you have your Azure subscription, create a single-service or multi-service Document Intelligence resource, in the Azure portal, to get your key and endpoint.
            * Analyze documents and get results
                * A POST request is used to analyze documents with a prebuilt or custom model. A GET request is used to retrieve the result of a document analysis call. The modelId is used with POST and resultId with GET operations
            * Get analyze results (GET Request)
                * After you call the Analyze document API, call the Get analyze result API to get the status of the operation and the extracted data. Before you run the command, make these changes
### This might be to generate embeddings for your query
* https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/embeddings?tabs=console
    * Generate embeddings with Azure OpenAI
        * **NOTE IT'S WITH FOUNDRY**

### Azure Database to support Vector Search. Clearly states azure cosmos DB
* This was linked from this article (https://learn.microsoft.com/en-us/azure/foundry/openai/tutorials/embeddings?tabs=command-line)
    * [Data source - Azure Cosmos DB for MongoDB vCore (classic)]https://learn.microsoft.com/en-us/azure/foundry-classic/openai/references/cosmos-db?tabs=python

# AI enrichment in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/cognitive-search-concept-intro
    * In Azure AI Search, AI enrichment refers to integration with Foundry Tools to process content that isn't searchable in its raw form. Through enrichment, analysis and inference are used to create searchable content and structure where none previously existed.

### Model monitoring: Not really for rag but the traditiona stuff
* https://github.com/statmike/gcp-mlops/blob/06bc8e2340bcce335e9e391bdf663c96fa206e5d/MLOps/Model%20Monitoring/bqml-model-monitoring-introduction.ipynb
* https://github.com/statmike/gcp-mlops/blob/06bc8e2340bcce335e9e391bdf663c96fa206e5d/MLOps/Model%20Monitoring/bqml-model-monitoring-tutorial.ipynb

# TO DO
# MAKE SURE COSMOS DB 
1. SUPPORTS AZURE AI SEARCH.
2. SUPPORTS RAG
3. YOU CAN PUT PDFS THERE AND IT CAN CONVERT THINGS TO EMBEDDINGS???
    * You can convert things to embeddings
    * Where do you store pdfs?
4. ALSO NEED TO CLEAN THE DATA.
    * https://learn.microsoft.com/en-us/azure/foundry/openai/tutorials/embeddings?tabs=command-line
        * this example does: "Next we'll perform some light data cleaning by removing redundant whitespace and cleaning up the punctuation to prepare the data for tokenization."



# Design a secure multitenant RAG inferencing solution
* https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag
* I think I can say
    * multitenant (tenant = matter). multiple people assigned to a tenant
    * Single-tenant RAG architecture w/ responses API File Search: This method gives you less control over indexing, retrieval, tenant routing, and authorization enforcement than application-controlled retrieval, such as a direct **Azure AI Search query**
        * So I think I have to use Azure AI Search.
    * https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data
        * Scale
            * When you work with services that **store your data**, consider the number of tenants, the volume of data, and the workload that you expect - both for each tenant individually and in aggregate.
                * Number of tenants = number of matters
                * Volume of data = depositions
                * Workload isn't that high. Tenants (matters) would be hit heavily at one point then probably very rarely
        * Performance Predictability
            * Tenants rarely have overalapping peaks. Requests are distributed evenly
            * It's important to consider Azure resource and request quotas as part of this decision. For example, suppose that you deploy a single storage account to contain all of your tenants' data. If you exceed a specific number of storage operations per second, Azure Storage rejects your application's requests, which affects all of your tenants. This behavior is called throttling.
                * Wouldn't happen for me.
        * **Data Isolation** **Need to think about. Where is the data being stored????**
            * He gives 4 different examples. Honestly I'm not sure which to use. There's also the issue of encryption keys, restore policies and storing them in different geographical locations.
        * Complexity of Implementation
            * keep your architecture as simple as possible
        * Complexity of management and operations
            * Management: Consider management operations, such as regular maintenance activities. If you use multiple servers, file stores, or databases, plan how to initiate and monitor the maintenance operations for each tenant's resources.
        * Cost
        * Approaches and patterns to consider
            * Deployment stamps pattern
                * In multitenant solutions, it's a good practice to create deployment stamps. This recommendation applies even when you use a multitenant database or sharded databases within a stamp. By modeling your solution as a stamp, you can easily redeploy it as new business opportunities arise.
                * Shared multitenant databases and file stores
                    * Multitenant app with dedicated databases for each tenant
                        * I think I need to do this
                        * Each tenant's data is isolated from the others' data, and you might be able to support some degree of customization for each tenant.
                        * For example, when you work with Azure SQL Database, you can consider elastic pools. For Azure Cosmos DB, you can provision throughput for a database, and the throughput is shared between the containers in that database.
                        * It's important to use automated deployment approaches when you provision databases for each tenant. Otherwise, the complexity of manually deploying and managing the databases becomes overwhelming.
            * File and blob storage
                * Consider the approach that you use to isolate data within a storage account. For example, you might deploy separate storage accounts for each tenant, or you might share storage accounts and deploy individual containers. Alternatively, you might create shared blob containers, and then you can use the blob path to separate data for each tenant.
                * Consider the Valet Key pattern when you provide clients with access to Storage resources.
                    * https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key
                        * Valet Key pattern
                            * Maybe I could use this but it seems like they're just assigned then taken away. We have people on our servers so this seems a bit much.
            * Cost allocation
                * In general, cloud-native services, like Azure Cosmos DB and Azure Blob Storage, provide more granular metrics to track and model the usage for a specific tenant. For example, Azure Cosmos DB provides the consumed throughput for every request and response.
    * Stores: I think multitenant is the answer. Sounds like you can query based on a filter and use Azure Cosmos DB
        # NEED TO MAKE SURE AZURE COSMOS DB SUPPORTS AZURE AI SEARCH
    * Store-per-tenant stores
        * **This is why I kinda think this would work**
        * Each tenant's data is encapsulated in its own store.
        * In the context of this AI scenario, a store-per-tenant store means that the necessary grounding data to bring relevancy into the context comes from an existing or new data store that only contains grounding data for the tenant. In this topology, the database instance is the discriminator that's used for each tenant.
    * Multitenant stores
        * Multiple tenants' data coexists in the same store
        * Data isolation is the most important concern when you use this approach.
        * You need to implement secure approaches to help ensure that tenants can only access their data. Data management can also be challenging if tenants have different data lifecycles that require operations such as building indexes on different schedules
        * Some platforms have features that you can use when you implement tenant data isolation in shared stores. For example, Azure Cosmos DB has native support for data partitioning and sharding. It's typical to use a tenant identifier as a partition key to provide some isolation between tenants. Azure SQL and Azure Database for PostgreSQL support row-level security. **However, these features aren't typically used in multitenant solutions because you have to design your solution around these features if you plan to use them in your multitenant store.**
        * In the context of this AI scenario, grounding data for all tenants commingle in the same data store. Therefore, every retrieval request must include a tenant discriminator and any user-level authorization filters. Apply these filters before you pass grounding data to the model.
    * Identity
        * Determine the number of identities for a user
            * Use a single identity for each person when possible. It simplifies account management for both the solution provider and users.
        * Grant users access to tenant data
            * In some solutions, the domain name of the user's sign-up email address can identify their associated tenant
            * If a single user needs to be granted access to multiple tenants, consider the following decisions:
                * The solution must support logic for identifying users and granting appropriate permissions across tenants.
                    * **Only read and upload? Is upload write?**
        * User sign-up process for local identities or social identities
            * The user principal name (UPN) used for identifying local identities must be clearly established. Common UPNs include email addresses, usernames
            * Define whether your solution automatically revokes user access to a tenant when appropriate. For example, when users leave an organization, there should be a manual or automated process in place to remove their access.
    * Define your tenant and authorization requirements
        * At the top of gemini_answer
        * In a document-based RAG application, you might want to restrict users' access to documents based on a tagging scheme or sensitivity levels assigned to the documents.
        * After you have a definition of what a tenant is and have a clear understanding of the authorization rules, use that information as requirements for your data store solution
    * Data Filtering
    * You can use data platform capabilities like row-level security, Azure AI Search security filters, or custom logic, data, or metadata to implement filtering. Apply filtering to every retrieval request, whether the application retrieves grounding data before it calls a model or an agent retrieves data during its execution loop. These platform features require a system design that preserves the tenant and user authorization context.
    * Encapsulate multitenant data logic
        * We recommend that you have an API in front of the storage mechanism that you use. The API acts like a gatekeeper that helps ensure that users only get access to information they're authorized to access.



#### NOTE
    * **A multitenant solution is used by multiple customers. Each customer, or tenant, consists of multiple users from the same organization, company, or group. In multitenant scenarios, you need to make sure that tenants, or individuals within tenants, are only able to incorporate grounding data that they're authorized to access.**
        * This would make me believe that if a matter is a tenant than I am using a multitenant solution. Multiple people need to access a specific tenant.
    * **NOTE: This article uses Microsoft Foundry Models as an example. However, you can apply most of the principles described in this article to foundation models on any platform.**
#### Single-tenant RAG architecture with Responses API file search
* This variant of the single-tenant RAG architecture uses the Responses API file search tool with a deployed Foundry Model to retrieve grounding data from vector stores like Azure AI Search.
* In this architecture, you either don't have your own orchestrator, or your orchestrator has fewer responsibilities. The Responses API file search tool retrieves relevant content from configured vector stores and adds it to the model context. This method gives you less control over indexing, retrieval, tenant routing, and authorization enforcement than application-controlled retrieval, such as a direct Azure AI Search query.
* The Responses API (https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/responses) file search tool integrates with vector stores, but the deployed model itself doesn't. The model receives grounding data in the same way as it does when an orchestrator retrieves the data.
* Workflow (italicized are same as multitenancy)
    * In this RAG architecture, the Responses API file search tool retrieves relevant tenant data from configured vector stores and adds it to the model context. The following steps describe a high-level workflow
        1. *A user issues a request to the intelligent web application.*
        2. *An identity provider authenticates the requestor.*
        3. The intelligent application derives the tenant context and authorization rules from the authenticated request. It configures the Responses API file search tool with authorized vector stores and file-attribute filters.
        4. The intelligent application calls the Responses API with the user's query. The file search tool retrieves authorized grounding data, adds it to the model context, and returns the model response to the intelligent application.
#### Multitenancy in RAG architecture
* In multitenant solutions, tenant data might exist in a tenant-specific store or coexist with other tenants in a multitenant store. Data might also be in a store that's shared across tenants. Only data that the user is authorized to access should be used as grounding data. The user should see only common or all-tenant data or data from their tenant that's filtered to help ensure that they see only the data that they're authorized to access.
* Workflow (italicize steps are same as above)
    ![multitenancy_rag_architecture](../images/multitenancy_rag_architecture.png "multitenancy_rag_architecture")
    1. *A user issues a request to the intelligent web application.*
    2. *An identity provider authenticates the requestor.*
    3. *The intelligent application calls the orchestrator API with the user's query and the authorization token for the user.*
    4. The orchestration logic extracts the user's query from the request and calls the appropriate data stores to fetch tenant-authorized, relevant grounding data for the query. The grounding data is added to the prompt that's sent to a deployed Foundry Model in the next step. Some or all of the following steps are included:
        1. The orchestration logic fetches grounding data from the appropriate tenant-specific data store instance and potentially applies security filtering rules to return only the data that the user is authorized to access.
        2. The orchestration logic fetches the appropriate tenant's grounding data from the multitenant data store and potentially applies security filtering rules to return only the data that the user is authorized to access.
        3. The orchestration logic fetches data from a data store that's shared across tenants.
    5. *The orchestration logic connects to the foundation model's inferencing API and sends the prompt that includes the retrieved grounding data. The results are returned to the intelligent application.*
#### Design considerations for multitenant data in RAG
1. Choose a store isolation model
    * Main architectural approaches are: store-per-tenant and multitenant stores. These approaches are in addition to stores that contain data shared across tenants. Your multitenant solution can use a combination of these approaches.
    * Architectural Approaches for Storage and Data in Multitenant Solutions
        * https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data
            * Key Considerations and Requirements
                1. Scale
                    * When you work with services that store your data, consider the number of tenants, the volume of data, and the workload that you expect - both for each tenant individually and in aggregate.
                2. Performance Predictability
                    * tenants rarely have overalapping peaks. Requests are distributed evenly
                    * These factors affect the level of isolation that you need to design for, the amount of resources that you need to provision, and the degree to which tenants can share resources
                        * Consider whether your tenants have overlapping peaks in their usage patterns over time.
                        * Consider whether all of your customers use your solution at the same time each day and whether requests are distributed evenly
                3. Data Isolation
                    * Examples
                        1. When you use Azure Cosmos DB, you can deploy separate containers for each tenant, and you can share databases and accounts between multiple tenants. Alternatively, you might consider deploying different databases or even accounts for each tenant, depending on the level of isolation that you require.
                        2. When you use Azure Storage for blob data, you can deploy separate blob containers for each tenant, or you can deploy separate storage accounts.
                        3. When you use Azure SQL, you can use separate tables in shared databases, or you can deploy separate databases or servers for each tenant.
                        4. In all Azure services, you can consider deploying resources within a single shared Azure subscription, or you can use multiple Azure subscriptions or even one subscription for each tenant.
                    * If you design a business-to-consumer (B2C) solution, it might be reasonable to have a single data store for all of your data. However, if your tenants need to meet specific compliance or regulatory standards, you might need to apply a higher level of isolation.
                    * You might need to isolate data though:
                        * Tenants need to use their own encryption keys
                        * Tenants have individual backup and restore policies
                        * Tenants need to have their data stored in different geographical locations
                4. Complexity of Implementation
                    * It's a good practice to keep your architecture as simple as possible
                5. Complexity of management and operations
                    * Management: Consider management operations, such as regular maintenance activities. If you use multiple servers, file stores, or databases, plan how to initiate and monitor the maintenance operations for each tenant's resources.
                    * Monitoring and metering: If you monitor or meter your tenants, consider how your solution reports metrics and whether it can easily link metrics to the tenant that triggered the request.
                    * Reporting
                    * Requirements: Consider your tenants' high availability requirements, such as uptime service-level agreements (SLAs), and disaster recovery requirements, such as recovery time objectives (RTOs) and recovery point objectives (RPOs). If tenants have different expectations, verify that you can meet each tenant's requirements.
                    * Migration: Consider how your data isolation approach affects backup, restore, migration, and offboarding processes. In a shared database, restoring a single tenant might require you to restore the database to a separate resource and selectively recover that tenant's data. 
                6. Cost
            * Approaches and patterns to consider
                * Several design patterns from the Azure Architecture Center are relevant to multitenant storage and data services. You might choose to follow one pattern consistently. Or you can consider mixing and matching patterns.
                * Deployment stamps pattern
                    * In multitenant solutions, it's a good practice to create deployment stamps. This recommendation applies even when you use a multitenant database or sharded databases within a stamp. By modeling your solution as a stamp, you can easily redeploy it as new business opportunities arise.
                    * Shared multitenant databases and file stores
                        * Multitenant app with dedicated databases for each tenant
                            * I think I need to do this
                            * Each tenant's data is isolated from the others' data, and you might be able to support some degree of customization for each tenant.
                            * For example, when you work with Azure SQL Database, you can consider elastic pools. For Azure Cosmos DB, you can provision throughput for a database, and the throughput is shared between the containers in that database.
                            * It's important to use automated deployment approaches when you provision databases for each tenant. Otherwise, the complexity of manually deploying and managing the databases becomes overwhelming.
            * File and blob storage
                * Consider the approach that you use to isolate data within a storage account. For example, you might deploy separate storage accounts for each tenant, or you might share storage accounts and deploy individual containers. Alternatively, you might create shared blob containers, and then you can use the blob path to separate data for each tenant.
                * Consider the Valet Key pattern when you provide clients with access to Storage resources.
                    * https://learn.microsoft.com/en-us/azure/architecture/patterns/valet-key
                        * Valet Key pattern
                            * Maybe I could use this but it seems like they're just assigned then taken away. We have people on our servers so this seems a bit much.
            * Cost allocation
                * In general, cloud-native services, like Azure Cosmos DB and Azure Blob Storage, provide more granular metrics to track and model the usage for a specific tenant. For example, Azure Cosmos DB provides the consumed throughput for every request and response.
* Store-per-tenant stores
    * **This is why I kinda think this would work**
    * Each tenant's data is encapsulated in its own store.
    * In the context of this AI scenario, a store-per-tenant store means that the necessary grounding data to bring relevancy into the context comes from an existing or new data store that only contains grounding data for the tenant. In this topology, the database instance is the discriminator that's used for each tenant.
* Multitenant stores
    * Multiple tenants' data coexists in the same store
    * Data isolation is the most important concern when you use this approach.
    * You need to implement secure approaches to help ensure that tenants can only access their data. Data management can also be challenging if tenants have different data lifecycles that require operations such as building indexes on different schedules
    * Some platforms have features that you can use when you implement tenant data isolation in shared stores. For example, Azure Cosmos DB has native support for data partitioning and sharding. It's typical to use a tenant identifier as a partition key to provide some isolation between tenants. Azure SQL and Azure Database for PostgreSQL support row-level security. **However, these features aren't typically used in multitenant solutions because you have to design your solution around these features if you plan to use them in your multitenant store.**
    * In the context of this AI scenario, grounding data for all tenants commingle in the same data store. Therefore, every retrieval request must include a tenant discriminator and any user-level authorization filters. Apply these filters before you pass grounding data to the model.
* Identity
    * Identity is a key aspect of multitenant solutions (https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/identity), including multitenant RAG solutions. 
    * The intelligent application should integrate with an identity provider to authenticate the identity of the user.
    * The multitenant RAG solution needs an identity directory that stores authoritative identities or references to identities. 
    * This identity needs to flow through the request chain and allow downstream services, such as the orchestrator or the data store itself, to identify the user.
    * You also need a way to map a user to a tenant so that you can grant access to that tenant data.
    * Architectural considerations for identity in a multitenant solution (more granular)
        * https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/identity
            * Identity components of your app are responsible for the following tasks:
                * authentication: Verify a user's identity
                * Authorization: Enforcing a user's permissiosn within the scope of a tenant
                * Store authentication and tenant authorization information
                    * Tenant-specific information, such as tenant roles and permissions, for authorization
            * Determine the number of identities for a user
                * Use a single identity for each person when possible. It simplifies account management for both the solution provider and users.
            * Grant users access to tenant data
                * In some solutions, the domain name of the user's sign-up email address can identify their associated tenant
                * If a single user needs to be granted access to multiple tenants, consider the following decisions:
                    * The solution must support logic for identifying users and granting appropriate permissions across tenants.
                        * **Only read and upload? Is upload write?**
                    * A clear mechanism should allow users to switch between tenants. This approach ensures a smooth user experience and prevents accidental cross-tenant access.
            * User sign-up process for local identities or social identities
                * The user principal name (UPN) used for identifying local identities must be clearly established. Common UPNs include email addresses, usernames
                * Some solutions might require tenant administrators to approve user sign-ups. This approval process allows for administrative control over who joins a tenant.
                * Define whether your solution automatically revokes user access to a tenant when appropriate. For example, when users leave an organization, there should be a manual or automated process in place to remove their access.
    * Define your tenant and authorization requirements
        * At the top of gemini_answer
        * In a document-based RAG application, you might want to restrict users' access to documents based on a tagging scheme or sensitivity levels assigned to the documents.
        * After you have a definition of what a tenant is and have a clear understanding of the authorization rules, use that information as requirements for your data store solution
* Data Filtering
    * You can use data platform capabilities like row-level security, Azure AI Search security filters, or custom logic, data, or metadata to implement filtering. Apply filtering to every retrieval request, whether the application retrieves grounding data before it calls a model or an agent retrieves data during its execution loop. These platform features require a system design that preserves the tenant and user authorization context.
* Encapsulate multitenant data logic
    * We recommend that you have an API in front of the storage mechanism that you use. The API acts like a gatekeeper that helps ensure that users only get access to information they're authorized to access.
    ![encapsulate_multitenant_data_logic](../images/encapsulate_multitenant_data_logic.png "encapsulate_multitenant_data_logic")
    * The API layer should:
        * Route the query to a tenant-specific store in a store-per-tenant model.
        * Select only data from the user's tenant in multitenant stores.
        * Use the appropriate identity for a user to support platform-enabled authorization logic.
        * Enforce custom security trimming logic.
        * Store access logs of grounding information for audit purposes.
    * Code that needs to access tenant data shouldn't be able to query the back-end stores directly. All requests for data should flow through the API layer. This API layer provides a single point of governance or security on top of your tenant data. This approach prevents the tenant and user data access authorization logic from reaching other areas of the application. This logic is encapsulated in the API layer. This encapsulation makes the solution easier to validate and test.
    


# Vector Search
    * https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/vector-search
        * You **CAN** use SQL Database: 
            * Has built-in vector search. 
            * DOES NO HAVE built-in rereanking. 
            * Vector data indexing algorithms: DiskANN and Ek-NN DOES NOT HAVE HNSW
            * Integration with Azure OpenAI and other components
                * Foundry IQ integration: No
                * Foundry Agent Service integration: Yes
                * Integrated Azure OpenAI embedding generation: Yes
                * **Semantic Kernel Integration**: Yes **This is big because TR and DR love this and use it**