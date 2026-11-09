* Would it be an idea to meet up next week so we can walk through 1-2 examples of shipping contract and cargo documents together, show how we digitize and automate the workflows, and take a bit of a deep dive so you can see our current AI orchestration process, the types of docs we deal with, and share your thoughts on how we can build on it?

## From Gemini and I added my notes

### 1. Implement Native Markdown Layout Extraction & Semantic Chunking for Maritime RAG
* What to Add: Instead of flat text parsing, use the Layout API’s Markdown output generation to preserve complex ship-broker tables, footnotes, and multi-column contract clauses, enabling clean semantic chunking for contract Q&A agents.
* Why it matters: Maritime contracts are riddled with structural tables (e.g., dispatch/demurrage matrices) and hierarchical clauses. Preserving semantic layout prevents tables from breaking during vectorization.
* Sources
    * Understanding Document Intelligence Layout API Markdown Output Format
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/markdown-elements?view=doc-intel-4.0.0
    * Retrieval-Augmented Generation with Azure Document Intelligence in Foundry Tools
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/retrieval-augmented-generation?view=doc-intel-4.0.0

### 2. Deploy Automated Custom Classification & Multi-Form Packet Splitting
* What to Add: Train custom document classification models combined with automated splitting (splitMode=auto) to ingest messy multi-document PDFs (e.g., a packet containing a charterparty, notice of readiness, and statement of facts all in one file) and dynamically route them to the correct extraction schema.
* Why it matters: In shipping operations, documents arrive as unclassified bundles from captains, port agents, and owners. Automatic classification eliminates manual sorting.
* Sources
    * Document Intelligence custom models
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/train/custom-model?view=doc-intel-4.0.0

### 3. Establish Confidence-Based Orchestration and Human-in-the-Loop Review
* What to Add: Implement programmatic routing rules driven by field-level, row-level, and cell-level confidence scores (introduced in recent GA updates). Automatically approve high-confidence financial figures (e.g., >0.95) while routing ambiguous laytime calculations to an operations reviewer.
* Why it matters: Demurrage disputes involve massive financial sums; an orchestrator-agent framework must flag low-confidence extractions to mitigate contractual liabilities.
* Sources
    * Interpret and improve accuracy and confidence scores
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/accuracy-confidence?view=doc-intel-4.0.0

### 4. Build Batch Processing Pipelines with Asynchronous Blob Storage Integration
* What to Add: Scale up workflow automation by connecting Azure Blob Storage containers directly to the Batch Analysis API, enabling asynchronous bulk processing of up to 10,000 historical or incoming cargo files per request with Managed Identity security.
* Why it matters: Maritime enterprises archive decades of voyage reports and historical contracts; asynchronous batch processing ensures high-throughput ingestion without timing out client applications.
* Sources
    * Document Intelligence batch analysis
        * https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/batch-analysis?view=doc-intel-4.0.0