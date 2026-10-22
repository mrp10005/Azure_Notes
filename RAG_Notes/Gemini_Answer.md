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