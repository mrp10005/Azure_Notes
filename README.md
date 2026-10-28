# 10/27/2026: To use
#### Azure_AI_Search
1. Setup_and_Management.md
    * Don't need to know everything but good for setting it up
2. Monitoring.md
    * Don't need to know everything but this is good for just monitoring.
3. Quickstart_Create_a_Skillset_in_the_Azure_Portal.md
    * Very high level overview
4. Azure_AI_Search.md
    * Explain what AI Search is
5. Quickstart_Vector_Search.md
    * Using an endpoint t ocreate a vector index, upload documents to the index and query the index

#### azure_search_classic_rag
* Good overview. README.md probably good enough

#### azure_search_openai_demo_rag
1. Evaluating_RAG_answer_quality.md
    * This is really important
2. rag_process_evaluator.md
    * This is really important

#### Really good demo of an entire project
* https://www.youtube.com/watch?v=j8i-OM5kwiY
* https://github.com/Azure-Samples/azure-search-openai-demo/tree/main
    * I think this is the code they used


# Azure_Notes
* https://www.youtube.com/@AzureInnovationStation/videos

1. What is Azure App Service?
    * https://www.youtube.com/watch?v=jRsLdWD8LGg
        * Benefits
        * When to use Azure App Service
2. Azure Integration Services
    * https://www.youtube.com/watch?v=4krAUCdFpgU
        * AIS
            * API Management
            * Logic Apps
            * Service Bus
            * Event Grid
3. What is Azure Container Apps
    * https://www.youtube.com/watch?v=mXutn5QAHjk

4. What is Azure Kubernetes Service
    * https://www.youtube.com/watch?v=XJb2C1nPsUA

5. What is Azure API Management
    * https://www.youtube.com/watch?v=LfQu4HEew64

6. How to Create Azure Container App
    * https://www.youtube.com/watch?v=_s0gxKuz9g0
    * Didn't start
7. What is Azure AI Foundry? (Now Microsoft Foundry) | 1 Minute Overview
    * https://www.youtube.com/watch?v=vgB1myP5lGk
8. How to use Microsoft Foundry? | Portal Demo
    * https://www.youtube.com/watch?v=9txdxa6hp7w&t=2s
    * **Good high level overview**

# Articles to Read
## MLOps
1. Generative AI operations for organizations with MLOps investments
    * https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops
        * **THIS IS REALLY GOOD**
2. Observability in generative AI
    * https://learn.microsoft.com/en-us/azure/foundry/concepts/observability
        * **THIS IS REALLY GOOD**
        * Observability enables teams to measure and improve both the quality and safety of AI outputs throughout the development lifecycle - from model selection through production monitoring.
        * AI observability refers to the ability to monitor, understand, and troubleshoot AI systems throughout their lifecycle. You can trace, evaluate, integrate automated quality gates into CI/CD pipelines, and collect signals such as evaluation metrics, logs, traces, and model outputs to gain visibility into performance, quality, safety, and operational health.
3. Introduction to Application Insights - OpenTelemetry observability
    * https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview?tabs=webapps
        * **Good overview to be able to talk about things**
4. Analyze metrics with Azure Monitor metrics explorer
    * https://learn.microsoft.com/en-us/azure/azure-monitor/metrics/analyze-metrics
        * From here: https://learn.microsoft.com/en-us/azure/azure-monitor/
## Foundry
1. Baseline Microsoft Foundry chat reference architecture
    * https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat
        * **THIS IS PROB REALLY GOOD**
        * Restricting each attorney to their matters
            * “Security filters for trimming results in Azure AI Search”
                * https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search
        * How to store pdfs
            * “Document-level access control in Azure AI Search”
                * https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview
        * Multiplex multiple users in one hosted agent session
            * https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/multiplex-session-users?tabs=python
        * **(not sure if this is helpful yet)** Baseline Highly available zone-redundant web application
            * https://learn.microsoft.com/en-us/azure/architecture/web-apps/app-service/architectures/baseline-zone-redundant
2. Tutorial: Build a RAG application
    * https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app?tabs=windows
1. What is Microsoft Foundry?
    * https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
2. Endpoints for Microsoft Foundry Models
    * https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints?tabs=python
3. Instant access to models in Microsoft Foundry (preview)
    * https://learn.microsoft.com/en-us/azure/foundry/concepts/instant-models?tabs=python%2Crest-api
4. Deployment overview for Microsoft Foundry Models
    * https://learn.microsoft.com/en-us/azure/foundry/concepts/deployments-overview
        * **SEEMS LIKE THE WORST WAY TO DO IT**
## Setting things up for GraphRAG
1. Can I use Azure Blob files to create a vector store
* https://learn.microsoft.com/en-us/answers/questions/2155222/can-i-use-azure-blob-files-to-create-a-vector-stor
2. Choose an Azure service for vector search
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
## API Management
1. AI gateway in Azure API Management
    * https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities
## Blob Storage
1. Manage blob containers using the Azure portal
* https://learn.microsoft.com/en-us/azure/storage/blobs/blob-containers-portal
## Authorizing data access in Azure
#### This probably is the least important. I'm not sure how an attorney would load and store data. I'm not sure if we give them some managed identity.
1. Authorize access to data in Azure Storage
* https://learn.microsoft.com/en-us/azure/storage/common/authorize-data-access?tabs=blobs
2. What is managed identities for Azure resources?
* https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview
3. Grant limited access to Azure Storage resources using shared access signatures (SAS)
* https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview



# videos I should look into:
## NOTE: HE HAS MASTERCLASSES BUT THEY'RE SEVERAL HOURS
1. Azure AI Agents with SharePoint: The complete Rag Setup
    * https://www.youtube.com/watch?v=tPhkwzdJL4c
    * **This has code**
    * Done
2. Complete Azure AI Search Masterclass! | Beginner to Expert!
    * https://www.youtube.com/watch?v=yu4M7OKjnR4
    * 1 hour 30 minutes
    * **this has code**
3. How to build an Azure AI Agent from Scratch (Email Reminder Agent) - (Azure Deep Dive)
    * https://www.youtube.com/watch?v=t63cMt-mrnM
    * **This has code**
        * **and I can see he has "Create the Web app" at 18:44**
4. How to Build a Microsoft Teams AI Agent Step-by-Step with Microsoft Foundry
    * https://www.youtube.com/watch?v=Aq2BfJeJFJI
    * **This has code**
___
1. Build an Agentic Rag with Azure aI Search and Microfot Foundry
    * https://www.youtube.com/watch?v=xXTuxKdzZrI
2. The modern azure RAG masterclass
    * https://www.youtube.com/watch?v=rD9WSxaV72o
        * **Might need to look more into Foundry ~2:50 he mentioned it**
        * He doesn't write any code. He uses Microsoft Foundry. IDK how a client would use it in prod.
        * Classic search is good - but he doesn't do any code
        * (19:00): Agentic Retrieval aka Foundry IQ
        * ~27:00 Azure pricing calculator to figure out how much things will cost

5. How to do full text searh in azure ai
    * https://www.youtube.com/watch?v=QwtscT6FwA8
6. Microsoft Foundry from Scratch: Build a Multi-Agent Orchestrator Step by Step
    * https://www.youtube.com/watch?v=quBnLAtyevc
    * **no code just in foundry**
7. Build a Complete Azure Portfolio Website + 3 Project & Contact Page
    * https://www.youtube.com/watch?v=F-P7stkNx0M
    * 3 hours
8. Complete Azure API Management Masterclass! | Beginner to Expert!
    * https://www.youtube.com/watch?v=MdIsc38YruM
    * 2 hours
4. How to use OpenAI in Azure API Management
    * https://www.youtube.com/watch?v=mScryOtyMLM
5. How to create AI Model deployment
    * https://www.youtube.com/watch?v=LLO0lOufbwc
6. how to use Microsoft Foundry - portal demo
    * https://www.youtube.com/watch?v=9txdxa6hp7w
7. How to create an azure management group in 2 minutes
    * https://www.youtube.com/watch?v=-aBTmu8sSwQ
8. How to create an azure resource grup - 1 minute
    * https://www.youtube.com/watch?v=ChkX5J-u3KI
9. Build an AI Agent from Scratch using microsoft foundry
    * https://www.youtube.com/watch?v=wL8H0RySf6I
10. This missing step after building AI Agents
    * https://www.youtube.com/watch?v=Ar8lC6Qma0o
