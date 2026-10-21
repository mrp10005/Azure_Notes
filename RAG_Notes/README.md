# For graph rag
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
    
* https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag
    * I think I can say:
        * Single-tenant RAG architecture with Responses API file search
            * NOTE: Obviously we need multitenant
                * The Responses API file search tool integrates with vector stores, but the deployed model itself doesn't. The model receives grounding data in the same way as it does when an orchestrator retrieves the data.
            * Workflow
                1. A user issues a request to the intelligent web application.
                2. An identity provider authenticates the requestor.
                3. The intelligent application derives the tenant context and authorization rules from the authenticated request. It configures the Responses API file search tool with authorized vector stores and file-attribute filters.
                4. The intelligent application calls the Responses API with the user's query. The file search tool retrieves authorized grounding data, adds it to the model context, and returns the model response to the intelligent application.
        * Multitenancy in RAG architecture
            * In multitenant solutions, tenant data might exist in a tenant-specific store or coexist with other tenants in a multitenant store. Data might also be in a store that's shared across tenants. Only data that the user is authorized to access should be used as grounding data. The user should see only common or all-tenant data or data from their tenant that's filtered to help ensure that they see only the data that they're authorized to access.
            * Workflow
                1. A user issues a request to the intelligent web application.
                2. An identity provider authenticates the requestor.
                3. The intelligent application calls the orchestrator API with the user's query and the authorization token for the user.
                4. The orchestration logic extracts the user's query from the request and calls the appropriate data stores to fetch tenant-authorized, relevant grounding data for the query. The grounding data is added to the prompt that's sent to a deployed Foundry Model in the next step. Some or all of the following steps are included:
                    1. The orchestration logic fetches grounding data from the appropriate tenant-specific data store instance and potentially applies security filtering rules to return only the data that the user is authorized to access.
                    2. The orchestration logic fetches the appropriate tenant's grounding data from the multitenant data store and potentially applies security filtering rules to return only the data that the user is authorized to access.
                    3. The orchestration logic fetches data from a data store that's shared across tenants.
                5. The orchestration logic connects to the foundation model's inferencing API and sends the prompt that includes the retrieved grounding data. The results are returned to the intelligent application.
        * Design considerations for multitenant data in RAG
            * Choose a store isolation model
                * https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data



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

### Getting Started
1. 
    * Source: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/ai-get-started
    * Comment:
        * Foundry IQ provides a unified, multisource knowledge layer that allows AI agents to retrieve and ground responses in enterprise data.
        * This layer is critical for implementing patterns like retrieval-augmented generation (RAG) to help ensure that AI outputs are accurate, current, and compliant.
### General
1. AI Workload/Architecture Documentation (https://learn.microsoft.com/en-us/azure/well-architected/ai/)
    * Technical design areas
        * Gounding Data Design
            * https://learn.microsoft.com/en-us/azure/well-architected/ai/grounding-data-design
                * This is good for key concepts on how to do things and I can probably just use the bullet points
        * Operational Design Areas
            * AI workload operations on Azure (https://learn.microsoft.com/en-us/azure/well-architected/ai/operations)
                * Ignore
            * MLOps and GenAIOps for AI workloads on Azure 
                * (https://learn.microsoft.com/en-us/azure/well-architected/ai/mlops-genaiops)
                    * *VERY* high level
            * Test and evaluate AI workloads on Azure
                * https://learn.microsoft.com/en-us/azure/well-architected/ai/test
                    * *VERY* high level
            * Responsible AI in Azure workloads
                * https://learn.microsoft.com/en-us/azure/well-architected/ai/responsible-ai
                    * *VERY* high level
2. Design Review Checklist
    * Reliability
        * https://learn.microsoft.com/en-us/azure/well-architected/reliability/checklist
            * *VERY* high level
    * Security
        * https://learn.microsoft.com/en-us/azure/well-architected/security/checklist
            * *VERY* high level
    * Cost Optimization
        * https://learn.microsoft.com/en-us/azure/well-architected/cost-optimization/checklist
            * *VERY* high level
### RAG
1. (**For the most part I know this**)Design and develop a RAG solution
    * Source: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide
    * Content: Walks you through: 
        * preparation phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-preparation-phase
        * chunking phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-chunking-phase
        * chunk enrichment phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-enrichment-phase
        * embedding phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-generate-embeddings
        * information retrieval phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-information-retrieval 
        * RAG prompt engineering: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-prompt-engineering
        * language model end-to-end evaluation phase: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-llm-evaluation-phase
    * I know most of this, although the language model end-to-end evaluation phase has things like relevance and how to calculate it, etc
2. (**for the most part I know this**)Choose an Azure service for vector search
    * https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/vector-search
    * I'm not sure which database I'd use or how to connect it
    * It lists data storage options
    * Search methods: full-text, hybrid, built-in reranking
    * Vector data indexing algorithms
    * Similarity and distance calculation capabilities
3. Design a secure multitenant RAG inferencing solution
    * **I THINK THIS IS ACTUALLY GOOD!!!!!!**
    * https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag


4. Agentic Retrieval (this is part of Foundry Tools because it's from teh Azure AI Search Documentation)
    * Available Foundry Tools: https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services
        * This lists Azure AI Search
        * https://learn.microsoft.com/en-us/azure/search/
            * This lists Agentic retrieval (RAG)
                * Agentic Retrieval
                    * Agentic retrieval in Azure AI Search
                        * https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview?tabs=quickstarts
                    * Tutorial: Build an end-to-end agentic retrieval solution using Azure AI Search
                        * https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-create-pipeline
                            * **NOTE: (Optional) Enforce permissions with per-request headers**
        * What is Azure AI Search?
            * https://learn.microsoft.com/en-us/azure/search/search-what-is-azure-search?tabs=indexing%2Cquickstarts
                * This talks about **classic search** and **agentic retrieval**

### Foundry Tools
1. What are Foundry Tools?
    * Source: https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services
    * About: Foundry Tools help developers and organizations rapidly create intelligent, cutting-edge, market-ready, and responsible applications with out-of-the-box and prebuilt and customizable APIs and models
    * Ex: Azure AI Search
        * https://learn.microsoft.com/en-us/azure/search/
            * Agentic Retrieval (RAG)
                * 

### Automate PDF form processing
1. Automate PDF forms processing
    * Honestly IDK if I even need this?
    * https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/automate-pdf-forms-processing

### Create an Azure AI Search index based on file content and metadata
1. Create an Azure AI Search index based on file content and metadata
    * Honestly not sure if I'd need this either??
    * https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/search-blob-metadata

### Index data from Azure Blob Storage
1. Index data from Azure Blob Storage
    * Might be something I would need? Need to figure out how data is uploaded and stored
    * https://learn.microsoft.com/en-us/azure/search/search-how-to-index-azure-blob-storage
        * The blob indexer imports content from Azure Blob Storage and makes it searchable in Azure AI Search. The indexer receives blobs in a single container as input. The output is a search index that stores searchable content and metadata in individual fields.
        * **Remember that an indexer can only index data from a single container.** If you need to index data from multiple containers and consolidate it into a single AI Search index, configure multiple indexers that all point to the same index.