# NOTE: It goes Account --> Containers --> and containers contain Blobs
* block blob: one single file like text
* append blob: Like block but used to append
* page: can store up to 1 TB
* **We add the matter number to each blob and that's used as the key field in the index**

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
* https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-create-index?tabs=push%2Cportal-check-index
* Can be done throug Azure portal, rest apis or azure sdks
* In Azure AI Search, you can store and query vectors in a search index. A vector index is defined by an index schema that has vector fields, nonvector fields, and a vector configuration section.
* Creating a vector index implicitly creates an embedding space that serves as the corpus for vector queries. The embedding space consists of all vector fields populated with embeddings from the same embedding model. At query time, the system compares the vector query to the indexed vectors and returns results based on semantic similarity.

#### Prepare documents for indexing
* Make sure your source documents provide the following content:
    * unique identifier: A field or a metadata property that uniquely identifies each document. All search indexes require a document key.
    * Non-vector content: Provide other fields with human-readable content.
    * Vector Content: A vectorized representation of your nonvector content for use at query time.

#### 1. Start with a basic index
* **Start with a minimum schema so that you have a definition to work with before adding a vector configuration and vector fields.**
* It's common to have a human-readable version of whatever content you intend to vectorize. For example, if you have a chunk of text from a PDF file, your index schema should have a field for plain-text chunks and a second field for vectorized chunks.
* Here's a basic index with a "name", a "fields" collection, and some other constructs for extra configuration:

![basic_index](images/basic_index.png "basic_index")

#### 2. Add a vector search configuration
* A vector configuration includes:
    * vectorSearch.algorithms used during indexing to create "nearest neighbor" information among the vector nodes. Either hnsw or exhaustiveKnn.
    * vectorSearch.compressions for scalar or binary quantization, oversampling, and reranking with original vectors.
    * vectorSearch.profiles for specifying multiple combinations of algorithm and compression configurations.
##### Steps for Adding a vector search configuration
1. Use the Create or Update Index REST API to create the index.
2. Add a vectorSearch section in the index that specifies the search algorithms used to create the embedding space

#### 3. Add a vector field to the fields collection
* Once you have a vector configuration, you can add a vector field to the fields collection. Recall that the fields collection must include a field for the document key, vector fields, and any other nonvector fields you need for hybrid search scenarios or chat model completion in RAG workloads.
##### Steps for adding a vector field to the fields collection
1. Use the Create or Update Index REST API to create the index and add a vector field to the fields collection.
2. Specify a vector field with the following attributes. You can store one generated embedding per field. For each vector field:
    * type must be a vector data type. 
    * dimensions is the number of dimensions generated by the embedding model
    * searchable must be true.
    * retrievable can be true or false.
    * stored can be true or false.
    * filterable, facetable, and sortable must be false.

#### Below shows the fields collection
```python
PUT https://my-search-service.search.windows.net/indexes/my-index?api-version=2026-04-01&allowIndexDowntime=true
Content-Type: application/json
api-key: {{admin-api-key}}
{
    "name": "{{index-name}}",
    "fields": [
        {
            "name": "id",
            "type": "Edm.String",
            "key": true,
            "filterable": true
        },
        {
            "name": "title",
            "type": "Edm.String",
            "searchable": true,
            "filterable": true,
            "sortable": true,
            "retrievable": true
        },
        {
            "name": "titleVector",
            "type": "Collection(Edm.Single)",
            "searchable": true,
            "retrievable": true,
            "stored": true,
            "dimensions": 1536,
            "vectorSearchProfile": "vector-profile-1"
        },
        {
            "name": "content",
            "type": "Edm.String",
            "searchable": true,
            "retrievable": true
        },
        {
            "name": "contentVector",
            "type": "Collection(Edm.Single)",
            "searchable": true,
            "retrievable": false,
            "stored": false,
            "dimensions": 1536,
            "vectorSearchProfile": "vector-profile-1"
        }
    ],
    "vectorSearch": {
        "algorithms": [
            {
                "name": "hnsw-1",
                "kind": "hnsw",
                "hnswParameters": {
                    "m": 4,
                    "efConstruction": 400,
                    "efSearch": 500,
                    "metric": "cosine"
                }
            }
        ],
        "profiles": [
            {
                "name": "vector-profile-1",
                "algorithm": "hnsw-1"
            }
        ]
    }
}
```

#### Load vector data for indexing
* Content that you provide for indexing must conform to the index schema and include a unique string value for the document key. Prevectorized data is loaded into one or more vector fields, which can coexist with other fields containing nonvector content.
* Push APIs
    * Use Documents - Index to load vector and nonvector data into an index. The push APIs for indexing are identical across all stable and preview versions. Use any of the following APIs to load documents
* Pull APIS (indexers)
    * Pull APIs refer to indexers that automate multiple indexing steps, from data retrieval and refresh to integrated vectorization, which encodes content for vector search.
    * Data sources must be a supported type
    * Skillsets provide the Text Split skill for data chunking, plus skills that connect to embedding models.
    * Skills and vectorizers are used to generate embeddings.
    * Indexers drive the indexing pipeline.
    * Field mappings, output field mappings, and deletion detection settings apply to vector and nonvector fields equally.
    * The dimensions of all vectors from the data source must be the same and match their index definition for the field they're mapping to. The indexer throws an error on any documents that don’t match.

#### Update a vector index
* To update a vector index, modify the schema and reload documents to populate new fields. APIs for schema updates include Create or Update Index (REST)

___
___
# Load and Manage
## What is a Data import
* https://learn.microsoft.com/en-us/azure/search/search-what-is-data-import
* Can use azure portal, rest apis or azure sdks
* This article describes the two basic workflows for populating an index on a search service: push your data into the index programmatically, or pull in the data using a search indexer.
* Both approaches load documents from an external data source. Although you can create an empty index, it's not queryable until you add the content.
#### Pushing data to an index
* The push model uses APIs to upload documents to an existing search index.
#### Pulling data into an index
* The pull model uses indexers and Logic Apps workflows connecting to a supported data source, automatically uploading the data into your index.
* Indexers from MSFT are available for Azure Blob Storage

## Load data into a search index in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-how-to-load-search-index?tabs=sdk-python%2Cverify-portal
* Can use azure portal, rest apis or azure sdks
#### Use the REST APIs
* Documents - Index is the REST API for importing data into a search index.
* The body of the request contains one or more documents to be indexed. Documents are uniquely identified through a case-sensitive key. Each document is associated with an action: "upload", "delete", "merge", or "mergeOrUpload". Upload requests must include the document data as a set of key/value pairs.
#### **IMPORTANT: How data import works**
* A search service accepts JSON documents that conform to the index schema. A search service can import and index plain text content and vector content in JSON documents.
    * Plain text content is retrieved from fields in the external data source, from metadata properties, or from enriched content that's generated by a skillset. Skills can extract or infer textual descriptions from images and unstructured content
    * Vector content is retrieved from a data source that provides it, or it's created by a skillset that implements integrated vectorization in an Azure AI Search indexer workload.
* **if content resides in a supported data source, running an indexer or using the import wizard can automate document retrieval, JSON serialization, and indexing.**

## Index large data sets in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-how-to-large-index
* Can use azure portal, rest apis or azure sdks
* These strategies assume familiarity with the two basic approaches for importing data: 
    * pushing data into an index
    * pulling in data from a supported data source using a search indexer. If your scenario involves computationally intensive AI enrichment, then indexers are required, given the skillset dependency on indexers.
#### Use indexers and the pull APIs (not going over push because it said not as good)
* Batching documents
* Parallel indexing over partitioned data
* Indexer schedules can resume processing at the last known stopping point
* Partitioning data into smaller individual data sources enables parallel processing. You can break up source data, such as into multiple containers in Azure Blob Storage, create a data source for each partition, and then run the indexers in parallel, subject to the number of search units of your search service.

## Delete Documents in a search index
* https://learn.microsoft.com/en-us/azure/search/search-how-to-delete-documents?tabs=rest%2Cverify-portal
* Can use azure portal, rest apis or azure sdks
#### Identify specific documents for deletion
#### Find the document key
#### Delete a single document
```python
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

# Set up the client
service_name = "<your-search-service-name>"
index_name = "hotels-sample"
api_key = "<your-admin-api-key>"

endpoint = f"https://{service_name}.search.windows.net"
credential = AzureKeyCredential(api_key)
client = SearchClient(endpoint=endpoint, index_name=index_name, credential=credential)

# Delete a document by key
result = client.delete_documents(documents=[{"HotelId": "18"}])
print(f"Deleted {len(result)} document(s)")
```

#### Delete documents in bulk
```python
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

# Set up the client
service_name = "<your-search-service-name>"
index_name = "hotels-sample"
api_key = "<your-admin-api-key>"

endpoint = f"https://{service_name}.search.windows.net"
credential = AzureKeyCredential(api_key)
client = SearchClient(endpoint=endpoint, index_name=index_name, credential=credential)

# Delete multiple documents by key
documents_to_delete = [
    {"HotelId": "doc1"},
    {"HotelId": "doc2"},
    {"HotelId": "doc3"}
]
result = client.delete_documents(documents=documents_to_delete)
print(f"Deleted {len(result)} document(s)")
```

## Update or rebuild an index in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-howto-reindex?tabs=sdk-python%2Cportal
* Can use azure portal, rest apis or azure sdks
#### update Content
* Incremental indexing and synchronizing an index against changes in source data is fundamental to most search applications. This section explains the workflow for adding, removing, or overwriting the content of a search index through the REST API, but the Azure SDKs provide equivalent functionality.
* The body of the request contains one or more documents to be indexed. Within the request, each document in the index is:
    * Identified by a unique case-sensitive key.
    * Associated with an action: "upload", "delete", "merge", or "mergeOrUpload".
    * Populated with a set of name/value pairs for each field that you're adding or updating.
#### Update an index schema
* The index schema defines the physical data structures created on the search service, so there aren't many schema changes that you can make without incurring a full rebuild.
* You can do an update with no rebuild but Some modifications require an index drop and rebuild, replacing a current index with a new one.
##### Updates requiring a rebuild
1. Get an index definition in case you need it for future reference
2. Consider using a backup and restore solution to preserve a copy of index content.
3. Drop the existing index. Queries targeting the index are immediately dropped.
4. Post a revised index, where the body of the request includes changed or modified field definitions and configurations
5. Load the index with documents from an external source. Documents are indexed using the field definitions and configurations of the new schema

# Index text
## Add synonyms in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-synonyms?tabs=rest%2Crest-assign
* Can use azure portal, rest apis or azure sdks
* A synonym map is a top-level resource that can be created once and used by many indexes.
* A synonym map applies to string fields.
* You can create and assign a synonym map at any time with no disruption to indexing or queries.
* Your search service can have multiple synonym maps, but within an index, a field definition can only have one synonym map assignment.
#### Create a synonym map
* The only supported format is solr
* REST example:
* In the below: 
    * Equivalency: USA, United States, United States of America\n
    * explicit (=>): Washington, Wash., WA => WA\n"
```python
POST /synonymmaps?api-version=2026-04-01
{
    "name": "geo-synonyms",
    "format": "solr",
    "synonyms": "
        USA, United States, United States of America\n
        Washington, Wash., WA => WA\n"
}
```
#### Manage synonym maps
* You can update a synonym map without disrupting query and indexing workload
* Whole document operation

#### Assign synonyms to fields
* A field must be of type Edm.String or Collection(Edm.String)
* A field must have "searchable":true
* A field can have only one synonym map
* REST example
```python
PUT /indexes?api-version=2026-04-01
{
    "name":"hotels-sample",
    "fields":[
        {
            "name":"description",
            "type":"Edm.String",
            "searchable":true,
            "synonymMaps":[
            "en-synonyms"
            ]
        },
        {
            "name":"description_fr",
            "type":"Edm.String",
            "searchable":true,
            "analyzer":"fr.microsoft",
            "synonymMaps":[
            "fr-synonyms"
            ]
        }
    ]
}
```

#### How synonyms are used during query execution
* Internally, the synonyms feature rewrites the original query with synonyms by using the OR operator.
* Synonyms apply to free-form text queries only and aren't supported for filters, facets, autocomplete, or suggestions.

#### Analyzers for text processing in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-analyzers
* Can use azure portal, rest apis or azure sdks
* An analyzer is a component of the full text search engine that's responsible for processing strings during indexing and query execution. Text processing (also known as lexical analysis) is transformative, modifying a string through actions such as these:
    * Remove non-essential words (stopwords) and punctuation
    * Split up phrases and hyphenated words into component parts
    * Lower-case any upper-case words
    * Reduce words into primitive root forms for storage efficiency and so that matches can be found regardless of tense
* The output of a lexical analyzer is a sequence of tokens.
* A match is more likely to occur when the same analyzer is used for both indexing and queries

#### Default analyzer = Standard Lucene analyzer
* **In Azure AI Search, an analyzer is automatically invoked on all string fields marked as searchable.**
* The best time to add and assign analyzers is during active development, when dropping and recreating indexes is routine.
    * If you change the analyzer on an existing field you hae to do either of these in prod: Update Index to incorporate the new field or mergeOrUpload to populate it

___
___
# Index Vectors

## Chunk large documents for RAG and vector search in Azure AI Search (Ignoring this in favor of use integrated vectorization)
* https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents
* Can use azure portal, rest apis or azure sdks
  #### Common Chunking Techniques
    * Ex: Fixed-size Chunks: Text Split Skill (splitting by pages (defined by character length))
#### Content overlap considerations
    * When you chunk data based on fixed size, overlapping a small amount of text between chunks can help maintain continuity and context. We recommend starting with a chunk size of 512 tokens (approximately 2,000 characters) and an initial overlap of 25%, which equals 128 tokens. This overlap ensures smoother transitions between chunks without excessive duplication.
#### * How chunking fits into the workflow
    * If you have large documents, insert a chunking step into indexing and query workflows that breaks up large text.  When using integrated vectorization, a default chunking strategy using the Text Split skill is common. You can also apply a custom chunking strategy using a custom skill.
#### Chunking Example
##### Text split Skill
* pages (default). Chunks are made up of multiple sentences.
                maximumPageLength defines the maximum number of characters or tokens in each chunk. 
* pageOverlapLength defines how many characters from the end of the previous page are included at the start of the next page.
* https://github.com/Azure/azure-search-vector-samples/blob/main/demo-python/code/data-chunking/textsplit-data-chunking-example.ipynb
    1. Upload sample PDF for chunking. They create a blob container on Azure Storage and load a single large PDF into the container
    2. Create the index and run the indexer
        * This step creates an index, data source, skillset, and indexer on Azure AI Search. The skillset includes a text split skill that chunks the data and calls the embedding model on Azure OpenAI. Vector and non-vector chunks are indexed in Azure AI Search.

        ![textsplit_data_chunking_example](../Rag_Notes/images/textsplit_data_chunking_example.png "textsplit_data_chunking_example")

## Set up integrated vectorization in Azure AI Search using REST (IMPORTANT)
* This is kind of confusing because it says "Send request" so I'm not sure if this example is in the Azure Portal because it says REST??
* https://learn.microsoft.com/en-us/azure/search/search-how-to-integrated-vectorization?tabs=prepare-data-storage%2Cprepare-model-aoai
* Can use azure portal, rest apis or azure sdks
* End-to-end workflow for integrated vectorization using REST
* In this article, you learn how to use a skillset to chunk and vectorize content from a supported data source. The skillset calls the Text Split skill or Document Layout skill for chunking and an embedding skill that's attached to a supported embedding model for chunk vectorization. You also learn how to store the chunked and vectorized content in a vector index.

#### Supported data sources
* Azure Blob Storage: This data source works with blobs and tables. You must use a standard performance (general-purpose v2) account. Access tiers can be hot, cool, or cold.
#### Supported embedding models
* Use one of the following embedding models for integrated vectorization
    * Azure OpenAI resources
        * text-embedding-ada-002
#### Role-based access
* You can use Microsoft Entra ID with role assignments or key-based authentication with full-access connection strings.
* To configure role-based access for integrated vectorization:
    1. On your search service, enable roles and configure a system-assigned managed identity.
    2. On your data source platform and embedding model provider, create role assignments that allow your search service to access data and models.
#### 1. Get connection information for Azure AI Search
* In this section, you retrieve the endpoint and Microsoft Entra token for your Azure AI Search service. Both values are necessary to establish connections in REST requests.
#### 2. Prepare your data
* Azure Blob Storage
    * There are lots of steps but I'll list a few
        * To obtain a connection string:
            * From the left pane, select Security + networking > Access keys.
            * Copy either connection string, which you specify later in Set variables.
        * (Optional) Synchronize deletions in your container with deletions in the search index. To configure your indexer for deletion detection:
            * Enable soft delete
            * Add custom metadata
#### 3. Prepare your embedding model
* In this section, you prepare your Azure AI resource for integrated vectorization by assigning roles, obtaining an endpoint, and deploying a supported embedding model.
* Steps
    1. Go to your Azure OpenAI resource in the Azure portal
    2. Assign roles
    3. To obtain the endpoint:
        * Keys and endpoints
        * Copy the endpoint for your Azure OpenAI resource. You specify this URL later in Set variables.
    4. To deploy an embedding model:
        * Sign in to the Foundry portal and select your Azure OpenAI resource.
        * Deploy a supported embedding model.
        * Copy the deployment and model names, which you specify later in Set variables. The deployment name is the custom name you chose, while the model name is the model you deployed, such as text-embedding-ada-002.
#### 4. Set variables
* In this section, you specify the connection information for your Azure AI Search service, your supported data source, and your supported embedding model.
* In Visual Studio Code, paste the following placeholders into your .rest or .http file. There are some more things than just this but it's adding variables depending on data source and embedding model
```python
@baseUrl = PUT-YOUR-SEARCH-SERVICE-URL-HERE
@token = PUT-YOUR-MICROSOFT-ENTRA-TOKEN-HERE
```
#### 5. Connect to your data
* In this section, you connect to a supported data source for indexer-based indexing. An indexer in Azure AI Search requires a data source that specifies the type, credentials, and container.
1. Use Create Data Source to define a data source that provides connection information during indexing.
```python
### Create a data source
POST {{baseUrl}}/datasources?api-version=2026-04-01  HTTP/1.1
  Content-Type: application/json
  Authorization: Bearer {{token}}

  {
    "name": "my-data-source",
    "type": "azureblob",
    "subtype": null,
    "credentials": {
        "connectionString": "{{storageConnectionString}}"
    },
    "container": {
        "name": "{{blobContainer}}",
        "query": null
    },
    "dataChangeDetectionPolicy": null,
    "dataDeletionDetectionPolicy": null
  }
```

* **To create the data source, select Send Request**

#### 6. Create a skillset
* In this section, you create a **skillset** that calls a built-in skill to **chunk** your content and an **embedding skill** to create vector representations of the chunks. The **skillset is executed during indexing in a later section.**

##### 6b. Call a built-in skill to chunk your content
* For built-in data chunking, Azure AI Search offers the Text Split skill and Azure Content Understanding skill. The Text Split skill breaks text into sentences or pages of a particular length, while the Azure Content Understanding skill performs semantic, layout-aware chunking that respects paragraph boundaries.
* **Use Create Skillset (It's an API) to define a skillset.**
##### 6c. Call an embedding skill to vectorize chunks
* To vectorize your chunked content, the skillset needs an embedding skill that points to a supported embedding model.
* If you're using the Azure OpenAI Embedding skill, set dimensions to the number of embeddings generated by your embedding model.

* Create Skillset to define a skillset. In the skills array call the Text split skill
```python
### Create a skillset
POST {{baseUrl}}/skillsets?api-version=2026-04-01  HTTP/1.1
  Content-Type: application/json
  Authorization: Bearer {{token}}

  {
    "name": "my-skillset",
    "skills": [
     {
       "@odata.type": "#Microsoft.Skills.Text.SplitSkill",
       "name": "my-text-split-skill",
       "textSplitMode": "pages",
       "maximumPageLength": 2000,
       "pageOverlapLength": 500,
       "maximumPagesToTake": 0,
       "unit": "characters",
       "defaultLanguageCode": "en",
       "inputs": [
        {
          "name": "text",
          "source": "/document/text",
          "inputs": []
        }
       ],
       "outputs": [
        {
          "name": "textItems"
        }
       ]
     },
     {
       "@odata.type": "#Microsoft.Skills.Util.ContentUnderstandingSkill",
       "name": "my-content-understanding-skill",
       "context": "/document",
       "chunkingProperties": {
         "method": "semantic",
         "unit": "tokens",
         "maximumLength": 500
       },
       "inputs": [
        {
          "name": "file_data",
          "source": "/document/file_data"
        }
       ],
       "outputs": [
        {
          "name": "text_sections",
          "targetName": "text_sections"
        }
       ]
     }
     {
       "@odata.type": "#Microsoft.Skills.Text.AzureOpenAIEmbeddingSkill",
       "resourceUri": "{{aoaiEndpoint}}",
       "deploymentId": "{{aoaiDeploymentName}}",
       "modelName": "{{aoaiModelName}}",
       "dimensions": 1536,
       "inputs": [
         {
           "name": "text",
           "source": "/document/text"
         }
       ],
       "outputs": [
         {
           "name": "embedding"
         }
       ]
     },
     {
       "@odata.type": "#Microsoft.Skills.Vision.VectorizeSkill",
       "context": "/document",
       "modelVersion": "2023-04-15",
       "inputs": [
         {
           "name": "url",
           "source": "/document/metadata_storage_path"
         },
         {
           "name": "queryString",
           "source": "/document/metadata_storage_sas_token"
         }
       ],
       "outputs": [
         {
           "name": "vector"
         }
       ]
     }
    ]
  }
```

* **It then says to create a skillset, select "Send request"**

#### 7. Create a vector index and add a Vectorizer to the index
* In this section, you set up physical data structures on your Azure AI Search service by creating a vector index. The schema of a vector index requires the following:
    * Name
    * Key field (string)
    * One or more vector fields
    * Vector configuration
* Vector fields store numerical representations of your chunked data. They must be searchable and retrievable, but they can't be filterable, facetable, or sortable. They also can't have analyzers, normalizers, or synonym map assignments.
* It's common to include plain-text equivalents of the content you want to vectorize.
1. Use Create Index to define the schema of a vector index
2. Add a vector search configuration to the vectorSearch section.
3. Add fields to the fields arrays. Include a key field for document identification, nonvector fields for human-readable content, and vector fields for embeddings.
5. add a Vectorizer to the index: You enable vectorization at query time by defining a vectorizer in your index. The vectorizer uses the embedding model that indexes your data to decode a search string or image into a vector for vector search
    * Add the Azure OpenAI vectorizer after vectorSearch.profiles
    * Specify your vectorizer in vectorSearch.profiles

```python
### Create a vector index
POST {{baseUrl}}/indexes?api-version=2026-04-01  HTTP/1.1
  Content-Type: application/json
  Authorization: Bearer {{token}}

  {
    "name": "my-vector-index",
    "fields": [
      {
        "name": "id",
        "type": "Edm.String",
        "key": true,
        "filterable": true
      },
      {
        "name": "title",
        "type": "Edm.String",
         "searchable": true,
         "filterable": true,
         "sortable": true,
         "retrievable": true
      },
      {
        "name": "titleVector",
        "type": "Collection(Edm.Single)",
         "searchable": true,
         "retrievable": false,
         "stored": true,
         "dimensions": 1536,
         "vectorSearchProfile": "vector-profile-hnsw"
      },
      {
        "name": "content",
        "type": "Edm.String",
         "searchable": true,
         "retrievable": true
      },
      {
        "name": "contentVector",
        "type": "Collection(Edm.Single)",
         "searchable": true,
         "retrievable": false,
         "stored": false,
         "dimensions": 1536,
         "vectorSearchProfile": "vector-profile-hnsw"
      }
    ],
    "vectorSearch": [{
      "algorithms": [
        {
          "name": "hnsw-algorithm",
          "kind": "hnsw",
          "hnswParameters": {
            "m": 4,
            "efConstruction": 400,
            "efSearch": 100,
            "metric": "cosine"
          }
        }
      ],
      "profiles": [
        {
          "name": "vector-profile-hnsw",
          "algorithm": "hnsw-algorithm",
          "vectorizer": "my-openai-vectorizer"
        }
      ]
      "vectorizers": [
        {
          "name": "my-openai-vectorizer",
          "kind": "azureOpenAI",
          "azureOpenAIParameters": {
            "resourceUri": "{{aoaiEndpoint}}",
            "deploymentId": "{{aoaiDeploymentName}}",
            "modelName": "{{aoaiModelName}}"
          }
        },
    }]
  }
```

* **To create the vector index, select Send request.**

#### 8. Create an Indexer
* In this section, you create an indexer to drive the entire vectorization pipeline, from data retrieval to skillset execution to indexing. 
1. Use Create Indexer (an API) to define an indexer that executes the vectorization pipeline.

```python
### Create an indexer
POST {{baseUrl}}/indexers?api-version=2026-04-01  HTTP/1.1
  Content-Type: application/json
  Authorization: Bearer {{token}}

  {
    "name": "my-indexer",
    "dataSourceName": "my-data-source",
    "targetIndexName": "my-vector-index",
    "skillsetName": "my-skillset",
    "schedule": {
      "interval": "PT2H"
    },
    "parameters": {
      "batchSize": null,
      "maxFailedItems": null,
      "maxFailedItemsPerBatch": null
    }
  }
  ```

  **To create the indexer, select Send request.**

## Tutorial: Optimize indexing using the push API (IMPORTANT)
* https://learn.microsoft.com/en-us/azure/search/tutorial-optimize-indexing-push-api
* Azure AI Search is available through the Azure portal, REST APIs, and Azure SDKs
* This tutorial explains how to efficiently index data using the push model by batching requests and using an exponential backoff retry strategy
    * Create an index
    * Test various batch sizes to determine the most efficient size
    * Index batches asynchronously
    * Use multiple threads to increase indexing speeds
    * Use an exponential backoff retry strategy to retry failed documents
#### 1. Create a search service

![search_service](images/search_service.png "search_service")

#### 2. Set up your environment
* They're opening some file that I have no idea is and adding the connection information from above to appsettings.json

#### 3. Code
* Hotel.cs and Address.cs contain the schema that defines the index
* ExponentialBackoff.cs contains code to optimize the indexing process as described in this article
* Program.cs contains functions that create and delete the Azure AI Search index, indexes batches of data, and tests different batch sizes

#### 4. Create the index
* This sample program uses the Azure SDK for .NET to define and create an Azure AI Search index. It takes advantage of the FieldBuilder class to generate an index structure from a C# data model class.
* The data model is defined by the Hotel class, which also contains references to the Address class. FieldBuilder drills down through multiple class definitions to generate a complex data structure for the index. Metadata tags are used to define the attributes of each field, such as whether it's searchable or sortable.
* The following snippets from the Hotel.cs file specify a single field and a reference to another data model class.
* hotel.cs snippet:

```python
. . .
[SearchableField(IsSortable = true)]
public string HotelName { get; set; }
. . .
public Address Address { get; set; }
. . .
```

* In the Program.cs file, the index is defined with a name and a field collection generated by the FieldBuilder.Build(typeof(Hotel)) method, and then created as follows:
```python
private static async Task CreateIndexAsync(string indexName, SearchIndexClient indexClient)
{
    // Create a new search index structure that matches the properties of the Hotel class.
    // The Address class is referenced from the Hotel class. The FieldBuilder
    // will enumerate these to create a complex data structure for the index.
    FieldBuilder builder = new FieldBuilder();
    var definition = new SearchIndex(indexName, builder.Build(typeof(Hotel)));

    await indexClient.CreateIndexAsync(definition);
}
```

#### 5. Test batch sizes
* Indexing documents in batches significantly improves indexing performance. These batches can be up to 1,000 documents or up to about 16 MB per batch.
* Determining the optimal batch size for your data is a key component of optimizing indexing speeds. The two primary factors influencing the optimal batch size are:
    * The schema of your index
    * The size of your data
* They have code that allowed them to determine the optimal batch size and got:
    * batch size: 100: 1.202 Mb/Second
    * Batch size: 1000: 2/313 Mb/second

#### 6. Index the Data
* They used multiple threads to send batch indexing requests concurrently to the service.
* Implement an exponential backoff retry strategy (not in the code). Just make a function

```python
// Create batch of documents for indexing
var batch = IndexDocumentsBatch.Upload(hotels);

// Create an object to hold the result
IndexDocumentsResult result = null;

// Define parameters for exponential backoff
int attempts = 0;
TimeSpan delay = TimeSpan.FromSeconds(2);
int maxRetryAttempts = 5;
```