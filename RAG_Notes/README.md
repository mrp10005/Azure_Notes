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