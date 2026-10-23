## I asked it what this meant:
* https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag
    * "Define your tenant and authorization requirements
    * When you build a multitenant RAG solution, you must define what a tenant is for your solution. The two common models to choose from are business-to-business and business-to-consumer models. The model that you choose helps you determine what other factors you should consider when you build your solution. Understanding the number of tenants is critical for choosing the data store model. A large number of tenants might require a model that has multiple tenants for each store. A smaller number of tenants might allow for a store-per-tenant model. The amount of data for each tenant is also important. Tenants that have large amounts of data might prevent you from using multitenant stores because of size limitations on the data store.
    * If you intend to expand an existing workload to support this AI scenario, you might have made this decision already. Generally speaking, you can use your existing data storage topology for the grounding data if that data store can provide sufficient relevancy and meet any other nonfunctional requirements. However, if you plan to introduce new components, such as a dedicated vector search store as a dedicated grounding store, then you still need to make this decision. Consider factors such as your current deployment stamp strategy, your application control plane impact, and any per-tenant data lifecycle differences, such as pay-for-performance situations."
* Gemini said:
    * Large number of small/medium tenants: If you have 2,000 distinct matters with 5–20 PDFs each, creating 2,000 separate databases/indexes is expensive and exceeds Azure AI Search service limits. Instead, you put all matters in one shared index (multitenant store) and use metadata filtering (matter_id == 12345) to keep them separated.
    * Do you need a brand-new database layer?
        * If your existing SQL/Cosmos database already holds your matter data, you might just enable vector search directly on it.
        * But if you're adding a dedicated vector engine like Azure AI Search, you must decide whether to build one big shared index with metadata filters or separate indexes per matter.


## Access Control and Identity

* **Microsoft Entra ID Access:** You should give your users access by integrating your web application with **Microsoft Entra ID** (formerly Azure Active Directory) as your identity provider to handle user authentication and authorization([https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-active-directory](https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-active-directory))]. Since lawyers often require access to multiple matters, you can utilize Microsoft Entra security groups, role-based access control (RBAC), or application roles mapped to specific matter IDs. When a lawyer logs in, their token or session will contain their authorized claims/permissions, allowing your backend to enforce strict filtering so they only query depositions they are assigned to([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].

---

## Architectural Pattern: Single-Tenant vs. Multitenant

* **Are you using a multitenant solution?** Yes, treating each legal matter as a distinct "tenant" constitutes a **logical multitenant architecture** (or silo/pool multitenancy depending on your database design). In this context, the "tenants" are the individual legal matters rather than separate corporate customers([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].
* **Multitenancy Architecture Details:** According to Azure guidance, multitenant RAG systems typically adopt a shared-data model with metadata filtering (where matter IDs act as a tenant discriminator in a shared vector database) or isolated data stores per matter([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].

---

## Data Ingestion, Storage, and RAG Workflow

* **Blob Storage and Containerization:** Yes, users can securely upload source files (like PDFs) to **Azure Blob Storage**([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))]. You can organize these files either by using separate storage containers per matter or by storing them in a shared container utilizing virtual folder paths containing the matter ID.
* **Conversion to Embeddings:** PDFs do not get queried in their raw format by the vector database. Instead, an ingestion pipeline processes them:
1. Documents are extracted and chunked into smaller text segments.
2. An embedding model (such as Azure OpenAI text-embedding models) converts text chunks into vector embeddings([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].
3. These embeddings—along with metadata tags like `matter_id`—are saved into your vector store (e.g., Azure AI Search or Azure Cosmos DB)([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].


* **Executing RAG and Returning Results:** When a lawyer asks a question on a specific deposition:
1. The web app authenticates the user via **Microsoft Entra ID** and derives their authorized matter context([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].
2. The orchestration layer applies security filters (e.g., filtering vector search results by `matter_id == <selected_matter>`) to ensure the user has rights to that data([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].
3. The relevant deposition chunks are retrieved from the vector store and appended as grounding context to a prompt sent to the LLM (e.g., Azure OpenAI Service)([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].
4. The generated answer and source citations are returned to the web application for the lawyer([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag))].

# End
___

# I asked i specifically how to do this site

* **Step 1: User Authentication**
* **How it works:** Lawyers log into the web application via an OpenID Connect / OAuth 2.0 flow integrated with **Microsoft Entra ID** (formerly Azure Active Directory)([https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-active-directory](https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-active-directory)). Entra ID authenticates their credentials and returns an ID token or access token containing claims about their identity and group memberships([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag)).
* **Source:** [Microsoft Entra Service Descriptions](https://learn.microsoft.com/en-us/office365/servicedescriptions/azure-active-directory) and [Azure Architecture Center: Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).


* **Step 2: Matter Selection and Authorization Check**
* **How it works:** Once logged in, the lawyer selects a matter ID from the application interface. The application's backend verifies authorization by cross-referencing the user's Entra ID group claims or database records to confirm the user is assigned to that specific matter ID, ensuring they have permission to access its data before any requests proceed(https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).
* **Source:** [Azure Architecture Center: Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).


* **Step 3: Uploading Documents and Permissions**
* **How it works:** Lawyers can upload PDF depositions directly to the interface. To perform uploads and reads securely, the application backend typically uses the **Valet Key pattern** combined with **User Delegation SAS (Shared Access Signatures)** backed by Microsoft Entra ID([https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/storage](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/storage)). The user has scoped write privileges restricted strictly to the designated matter's container or path via a time-limited token, preventing access to other matters([https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/storage](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/storage)).
* **Source:** [Azure Architecture Center: Multitenancy and Azure Storage](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/storage).


* **Step 4: Document Storage Architecture**
* **How it works:** In a multitenant solution using Azure Blob Storage, you can isolate files either by giving **each matter its own dedicated blob container** within a storage account or by using a shared container with virtual folder paths containing the matter ID (e.g., `/matter-id/filename.pdf`)(https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/blob-storage). Creating separate containers per matter provides a stronger access-control and management boundary(https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/blob-storage).
* **Source:** [Azure Architecture Center: Multitenancy and Azure Blob Storage](https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/service/blob-storage).


* **Step 5: Converting PDFs to Vectors**
* **How it works:** When a PDF is uploaded or queued, an ingestion pipeline extracts the text from the document, splits it into smaller manageable text chunks, and sends those chunks to an embedding model API (such as **Azure OpenAI text-embedding-ada-002** or **text-embedding-3**)(https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag). The model returns high-dimensional vector arrays representing the semantic meaning of the text chunks.
* **Source:** [Azure Architecture Center: Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).


* **Step 6: Storing and Indexing Vectors in Azure**
* **How it works:** The generated vectors and their text chunks are stored in a vector store like **Azure AI Search** or **Azure Cosmos DB** [1.1.3]. During indexing, every vector chunk is tagged with metadata attributes—specifically including the `matter_id`(https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag). In Azure AI Search, the `matter_id` field is explicitly configured in the index schema as **filterable** and **searchable** so that metadata filtering can be efficiently enforced(https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/boost-rag-performance-enhance-vector-search-with-metadata-filters-in-azure-ai-se/4208985).
* **Source:** [Azure AI Community Blog: Boost RAG Performance with Metadata Filters in Azure AI Search](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/boost-rag-performance-enhance-vector-search-with-metadata-filters-in-azure-ai-se/4208985) and [Azure Architecture Center: Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).


* **Step 7: Calling the LLM API and Returning Results**
* **How it works:** When a user submits a question on the website, the orchestrator constructs a query that includes a **pre-filter** matching the selected `matter_id` (derived from the user's verified session token) to restrict vector similarity search strictly to that matter's data([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag), [https://www.dataaihub.co/learn/metadata-filtering](https://www.dataaihub.co/learn/metadata-filtering)). The relevant deposition text chunks are retrieved, appended as grounding context into a prompt, and sent to the **Azure OpenAI chat completion API**([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag)). The generated answer and source citations are then returned through the web application backend to the user([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag)).
* **Source:** [Azure Architecture Center: Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag).


# End
___

# I then asked it about MLOps and GenAIOps and gave it this article as a reference:
### https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops

Building a production RAG system specifically for legal depositions requires expanding traditional software monitoring into end-to-end **GenAIOps observability**. Because legal matters require high accuracy, strict auditability, and absolute tenant isolation, telemetry must span three primary layers: **Retrieval Metrics**, **Model / Response Metrics**, and **Security & Infrastructure Auditing**.

---

### 1. Vector Retrieval Telemetry (Data & RAG Layer)

* **Search Latency and Recall Quality:** Log query execution time on Azure AI Search. Track retrieval metrics such as top-$k$ similarity scores and cosine distance to detect if the index is retrieving relevant deposition chunks or low-confidence background noise([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops)).
* **Metadata Filtering Integrity:** Instrument OpenTelemetry spans on vector queries to verify that the `matter_id` pre-filter is strictly applied on every database execution, preventing cross-matter data leakage([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops), [https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782](https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782)).
* **Index & Embedding Pipeline Tracking:** Monitor chunking execution times, document embedding latencies (via Azure OpenAI text-embedding models), and ingestion drop-rates to catch corrupted or unreadable PDFs early during ingestion([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops)).

---

### 2. LLM Inferencing & Model Telemetry

* **Token Usage & Cost Tracking:** Record `prompt_tokens`, `completion_tokens`, and total token consumption broken down by `matter_id` and individual user ID using Azure Monitor / Log Analytics. This provides operational visibility into API costs per legal matter([https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html](https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html), [https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops)).
* **Latency & Time-to-First-Token (TTFT):** Track end-to-end response times, breaking down latency into vector search duration, prompt assembly time, and LLM output generation stream duration to identify backend bottlenecks([https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html](https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html), [https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782](https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782)).
* **Evaluations & Quality Metrics (Grounding/Hallucination):** Run automated evaluation pipelines (using Azure AI Evaluation SDK or MLflow) to compute metrics like **Groundedness** (verifying the answer relies *only* on retrieved deposition text), **Relevance**, and **Coherence**([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops), [https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/continuously-monitor-your-genai-application-with-azure-ai-foundry-and-azure-moni/4303450](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/continuously-monitor-your-genai-application-with-azure-ai-foundry-and-azure-moni/4303450)).

---

### 3. OpenTelemetry Distributed Tracing & Operations

* **End-to-End Tracing Spans:** Implement OpenTelemetry instrumentations (via Azure Monitor Application Insights) to trace each request across its lifecycle:
1. *Root Span:* Web request from attorney UI.
2. *Child Span 1:* User authentication and Entra ID claim/permission verification.
3. *Child Span 2:* Query embedding generation and Azure AI Search retrieval (capturing retrieved chunk IDs).
4. *Child Span 3:* Azure OpenAI Chat Completion API call (capturing latency, prompt versions, and token counts)([https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782](https://techcommunity.microsoft.com/blog/educatordeveloperblog/tracing-the-conversation-open-telemetry-and-ai-toolkit-for-genai-performance-ins/4471782)).


* **Prompt Engineering Versioning:** Store system prompt templates in a git-backed registry or Azure AI Foundry prompt registry. Tag every telemetry trace with the active `prompt_version` to measure performance changes across system prompt updates([https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html](https://microsoftlearning.github.io/mslearn-genaiops/docs/05-monitoring-tracing.html), [https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops)).
* **Content Safety & Responsible AI Auditing:** Log input/output safety evaluations (e.g., Azure AI Content Safety flags) and maintain detailed audit logs of who queried which matter and which exact deposition source chunks were cited for legal compliance([https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/genaiops-for-mlops)).