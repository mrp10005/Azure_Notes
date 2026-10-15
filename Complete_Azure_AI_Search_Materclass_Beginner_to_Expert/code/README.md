# Azure AI Search - Frankie's Bakery Demo

This project demonstrates how to create an Azure AI Search index using Python, with examples for both keyword-only search and vector search capabilities.

## 📋 Prerequisites

Before you begin, you'll need:

1. **Azure Subscription** with the following resources:
   - Azure AI Search service
   - Azure Storage Account with a blob container named `frankies-bakery-product-catalog`
   - Azure AI Foundry resource (or Azure OpenAI service) with an embedding model deployed

2. **Python 3.8+** installed on your machine

3. **Sample Data**: JSON files with product catalog data in your blob storage container

## 🔧 Setup Instructions

### Step 1: Clone or Download the Project

Ensure you have the following files in your project directory:
- `frankies_bakery_product_catalog_keyword_only.py`
- `frankies_bakery_product_catalog_with_vector.py`
- `requirements.txt`
- `sample.env`

### Step 2: Create Python Virtual Environment

Open a terminal in the project directory and run:

```bash
# Create virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
.\venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

1. **Copy the sample environment file:**
   ```bash
   copy sample.env .env
   ```
   *(On macOS/Linux, use `cp sample.env .env`)*

2. **Fill in your Azure credentials in the `.env` file:**

   | Variable | Description | How to Find It |
   |----------|-------------|----------------|
   | `AZURE_SEARCH_SERVICE` | Your AI Search endpoint | Azure Portal → AI Search resource → Overview → URL (e.g., `https://my-search.search.windows.net`) |
   | `AZURE_SEARCH_KEY` | Admin key for AI Search | Azure Portal → AI Search → Settings → Keys → Primary admin key |
   | `AZURE_STORAGE_CONNECTION` | Storage account connection string | Azure Portal → Storage Account → Security + networking → Access keys → Connection string |
   | `AI_FOUNDRY_AI_SERVICES_URL` | AI Foundry/Cognitive Services endpoint | Azure Portal → AI Foundry resource → Keys and Endpoint → Endpoint (e.g., `https://my-foundry.cognitiveservices.azure.com`) |
   | `AI_FOUNDRY_KEY` | AI Foundry/Cognitive Services key | Azure Portal → AI Foundry resource → Keys and Endpoint → KEY 1 |
   | `FOUNDRY_EMBEDDING_DEPLOYMENT_NAME` | Deployment name of your embedding model | Azure AI Foundry Studio → Deployments → Name of your embedding deployment |
   | `FOUNDRY_EMBEDDING_MODEL_NAME` | Embedding model name | The actual model name (e.g., `text-embedding-3-large`, `text-embedding-ada-002`) |

   **Example `.env` file:**
   ```env
   AZURE_SEARCH_SERVICE="https://my-search-service.search.windows.net"
   AZURE_SEARCH_KEY="ABCdef123XYZ456..."
   AZURE_STORAGE_CONNECTION="DefaultEndpointsProtocol=https;AccountName=mystorageacct;AccountKey=abcd1234...;EndpointSuffix=core.windows.net"
   AI_FOUNDRY_AI_SERVICES_URL="https://my-foundry.cognitiveservices.azure.com"
   AI_FOUNDRY_KEY="abc123def456..."
   FOUNDRY_EMBEDDING_DEPLOYMENT_NAME="text-embedding-3-large"
   FOUNDRY_EMBEDDING_MODEL_NAME="text-embedding-3-large"
   ```

### Step 5: Prepare Your Data

Upload your product catalog JSON files to an Azure Blob Storage container named `frankies-bakery-product-catalog`.

**Expected JSON format:**
```json
{
  "product_id": "001",
  "name": "Sourdough Bread",
  "description": "Artisan sourdough with a crispy crust",
  "category": "Bread",
  "price": 5.99,
  "availability": "In Stock",
  "ingredients": "Flour, water, salt, sourdough starter",
  "rating": 4.8,
  "release_date": "2024-01-15T00:00:00Z",
  "tags": ["artisan", "sourdough", "fresh"],
  "image_url": "https://example.com/sourdough.jpg"
}
```

## 🚀 Running the Examples

### Example 1: Keyword-Only Search (Full-Text Search)

This example creates a basic search index with full-text search capabilities only (no vectors).

```bash
python frankies_bakery_product_catalog_keyword_only.py
```

**What it does:**
- Creates a search index with fields optimized for text search
- Sets up a data source connected to your blob storage
- Creates and runs an indexer to populate the index
- Uses standard Lucene analyzers for text processing

**Expected output:**
```
frankies-bakery-full-text-code-demo-idx created or updated
Data source 'frankies-bakery-full-text-code-demo-ds' created or updated
frankies-bakery-full-text-code-demo-idxr is created and running. Give the indexer a few minutes before running a query.
```

### Example 2: Vector Search (Hybrid Search with Embeddings)

This example creates an advanced search index with both keyword search AND vector embeddings for semantic search.

```bash
python frankies_bakery_product_catalog_with_vector.py
```

**What it does:**
- Creates a search index with vector search capabilities
- Sets up HNSW (Hierarchical Navigable Small World) algorithm for vector search
- Creates a skillset that:
  - Merges description and tags fields
  - Generates embeddings using Azure OpenAI
- Creates an indexer that enriches documents with vector embeddings
- Enables hybrid search (keyword + semantic)

**Expected output:**
```
frankies-bakery-demo-with-vectors-idx created or updated
Data source 'frankies-bakery-demo-with-vectors-ds' created or updated
frankies-bakery-demo-with-vectors-ss created
frankies-bakery-demo-with-vectors-idxr is created and running. Give the indexer a few minutes before running a query.
```

## ⏱️ Wait Time

After running either script, **wait 2-5 minutes** for the indexer to complete. The indexer needs time to:
1. Connect to your blob storage
2. Read and parse JSON documents
3. Apply any skills (for vector example)
4. Index all documents

## ✅ Verify Your Index

You can verify your index in the Azure Portal:

1. Go to your Azure AI Search resource
2. Click on **Indexes** in the left menu
3. You should see:
   - `frankies-bakery-full-text-code-demo-idx` (if you ran the keyword example)
   - `frankies-bakery-demo-with-vectors-idx` (if you ran the vector example)
4. Click on the index name to see document count and fields

## 🔍 Key Differences Between Examples

| Feature | Keyword-Only | Vector Search |
|---------|-------------|---------------|
| **Search Type** | Full-text keyword search | Hybrid (keyword + semantic) |
| **Embedding Required** | ❌ No | ✅ Yes |
| **AI Foundry Dependency** | ❌ No | ✅ Yes |
| **Skillset** | None | Merge + Embedding skills |
| **Use Case** | Exact match, filter-heavy queries | Semantic search, "fuzzy" queries |
| **Vector Field** | None | `content_vector` (1024 dimensions) |

## 📝 Common Index Fields

Both indexes include these searchable fields:
- `product_id` (key)
- `name`
- `description`
- `category`
- `price`
- `availability`
- `ingredients`
- `rating`
- `release_date`
- `tags`
- `image_url`

The vector example adds:
- `merged_text` - Combined description and tags
- `content_vector` - 1024-dimensional embedding vector

## 🐛 Troubleshooting

### "Module not found" errors
```bash
pip install -r requirements.txt
```

### "Authentication failed"
- Double-check your keys in the `.env` file
- Ensure there are no extra quotes or spaces
- Verify keys are still valid in Azure Portal

### "Data source connection failed"
- Verify your storage connection string
- Ensure the blob container `frankies-bakery-product-catalog` exists
- Check that container has JSON files

### "Indexer failed" (Vector example)
- Verify your embedding deployment is running in AI Foundry
- Check that deployment name matches your `.env` file
- Ensure the model supports 1024 dimensions (or adjust code)
- Verify AI Foundry key has sufficient permissions

### Empty index (0 documents)
- Wait a few more minutes for indexer to complete
- Check indexer status in Azure Portal (Search → Indexers)
- View indexer execution history for error details

## 🎯 Next Steps

After creating your indexes, you can:
1. Query them using the Azure Portal Search Explorer
2. Build a Python query script using `azure-search-documents`
3. Integrate search into your application
4. Experiment with hybrid search (combining keyword + vector results)
5. Add more skills to enrich your data (language detection, key phrase extraction, etc.)

## 📚 Additional Resources

### Documentation
- [Azure AI Search Documentation](https://learn.microsoft.com/azure/search/)
- [Python SDK Reference](https://learn.microsoft.com/python/api/overview/azure/search-documents-readme)
- [Vector Search Overview](https://learn.microsoft.com/azure/search/vector-search-overview)
- [Skillset Concepts](https://learn.microsoft.com/azure/search/cognitive-search-working-with-skillsets)

### Video Tutorials (Azure Innovation Station)
- [Azure Innovation Station YouTube Channel](https://www.youtube.com/@AzureInnovationStation) - Full channel with Azure tutorials
- [Azure AI Search Masterclass](https://youtu.be/yu4M7OKjnR4?si=g3ZBmXi4GE1KAdNv) - Azure AI Search Masterclass 


## 🆘 Support

If you encounter issues:
1. Check the Azure Portal for detailed error messages in Indexer execution history
2. Review the `.env` file for correct values
3. Ensure all Azure resources are in the same region (recommended)
4. Verify your Azure subscription has sufficient quota

---

**Happy Searching! 🔍🥐**
