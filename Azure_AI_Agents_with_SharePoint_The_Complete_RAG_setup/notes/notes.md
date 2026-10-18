https://www.youtube.com/watch?v=tPhkwzdJL4c
* Azure AI Agent that uses RAG to connect to SharePoint Data

### Three ways to use SharePoint with an agent
1. Foundry SharePoint tool
    * Tool the agent calls directly
    * Queries SharePoint live
    * Nothing to build or refresh
    * CoPilot Retrival API: M365 CoPilot license or pay-as-you-go
2. Remote Knowledge Source
    * A knowledge source in Azure AI Search
    * Queries SharePoint live at retrieval time
    * No index. No indexer
    * CoPilot Retrieval API: M365 CoPilot license or pay-as-you-go
3. Indexed Knowledge Source (this is what we're doing)
    * A knowledge source with an index
    * The indexer copies content on a schedule.
    * You own the index schema and the way citations are displayed
    * Azure Only: No copilot license needed

### The Architecture: Three Paths
![Agents_w_Sharepoint_Architecture](../images/Agents_w_Sharepoint_Architecture.png "Agents_w_Sharepoint_Architecture")
* Path A: Agent in Foundry connects to Sharepoint as a tool and the tool calls the copilot retrival api which goes to sahre point
* Path B: Azure AI Search Tool: This is how we connected to indexes before foundry IQ. This connected to indexes. The sharepoint data is indexed
* (2:33) Path C: Foundry IQ a new name for the Azure AI Search service in Azure itself. When you're calling Foundry IQ, there's a knowledge base (which may have an agent that can extract data or summarize). Knowledge Sources (probably data you load). The knowledge Base could have sources that are queired from the agent or the knowledge base agent. 
    * The knowlege source method could use the Remote SharePoint method, which does call the Retrieval API, or you can use the indexed sharepoint.
    * (3:27) If you're using Foundry IQ, you can have multiple knowlede sources. So, you can have your remote SharePoint live data but you acn also have other data sources.
        * This is multiple knowlege sources connecting to the Knowledge Base. Foundry IQ can then call multiple sources.
        * BUT, if you want to have data indexed, instead of using the copilot retrieval api you may have multiple knowlege sources and your SharePoint index.
        * If you don't have multiple knowledge sources or aren't using Foundry IQ then you could just use the Azure AI Search tool (kinda the older way to call indexes)
            * Azure AI Search: Could only query one index
            * Foundry IQ allows us to query multiple different types on indexes, or knowledge sources
* (4:42): What we'll do in this demo
    * Create our resources and use the Azure AI Search Tool
    * after you see how it works with an agent that's using that Azure AI search tool and the  index information from SharePoint, then we're going to set up Foundry IQ so that you can see how it works using Foundry IQ with a knowledge base and a knowledge source that calls that same indexed information from SharePoint.

### The Demo: Six Steps
0. SharePoint Library: Review the library and submit the indexer access form. It approves automatically
1. Create Azure Resources: Care the Azure resoucres: MSFT Foundry, Azure AI Search and the model deployments
2. App Registration: Create the app registration and grant admin consent. AI Search reads SharePoint with it
3. Index + Indexer + Skillset + Data source: Run the code: data source, skillset, index, indexer. The data source is the SharePoint piece
4. Foundry to AI Search Connection: Create the Foundry connection to Azure AI Search.
5. Foundry Agent: Wire up the agent and test it in the portal.

### (6:49) Permissions you Need
![Agents_w_Sharepoint_Permissions](../images/Agents_w_Sharepoint_Permissions.png "Agents_w_Sharepoint_Permissions")

### (8:30) The three fields that make citation work (this is good because it makes citations for you)
![Agents_w_Sharepoint_Citation_Fields](../images/Agents_w_Sharepoint_Citation_Fields.png "Agents_w_Sharepoint_Citation_Fields")
* Allows you to have a link to the sharepoint document. To work you need these fields to be set up.
* Fields: The AI Search tool recognizes they may have citations it can then reference with your agent.
* The fields the ai search tool uses. Within the search index itself if they have searchable then the agent source can find them. You have to set these in code
* item_weburi: In the field called: metadata_spo with the item_weburi. item_weburi is the prefix at the end you look for
* item_name: Name of the document itself.
* Searchable: The search index must have searchable True.
    * Also set up in the code

### (10:43): Code
#### (11:46): First he opened up SharePoint
* Showed a folder called "bakery-knowledge" in Documents. Within that there were three pdfs. This is the data that's queried when we call our agent.
* At the bottom right, there is a Path link. This gives us the link we need to the specific folder in SharePoint with our library of data we want to reference. 
* He copied and pasted it and put it into .env for SHAREPOINT_LIB_URL.
* SHAREPOINT_SITE_URL: Same thing but w/o the actual library itself
    * This is the actual location we'll be using for indexing our SharePoint data
* **NOTE:** 13:04: Note on when using the sharepoint index method, not the copilot retrieval method, there's a form you have to fill out to do the preview version to get the indexer for sharepoint data. "All requests are approved automatically"
* https://learn.microsoft.com/en-us/azure/search/search-how-to-index-sharepoint-online\
![Agents_w_Sharepoint_SharePoint_Path_Link](../images/Agents_w_Sharepoint_SharePoint_Path_Link.png "Agents_w_Sharepoint_SharePoint_Path_Link")

#### (14:00) Creating Azure resources
1. Image below is the Azure Overview Screen. He clicked Create
![Agents_w_Sharepoint_Azure_Overview](../images/Agents_w_Sharepoint_Azure_Overview.png "Agents_w_Sharepoint_Azure_Overview")
2. Image below Search Azure AI Search in the Marketplace in the Search Bar. He then clicked "Create" in Azure AI Search to create an AI Search Resource within our Resource Group
![Agents_w_Sharepoint_Azure_Marketplace_Search](../images/Agents_w_Sharepoint_Azure_Marketplace_Search.png "Agents_w_Sharepoint_Azure_Marketplace_Search")
3. Image below is after Creating the AI Search Resource. Make sure it's in the same Location (region) as the Resource Group
![Agents_w_Sharepoint_Azure_Search_Service](../images/Agents_w_Sharepoint_Azure_Search_Service.png "Agents_w_Sharepoint_Azure_Search_Service")
4. 14:42: He Clicked Pricing Tier. Serverless is new. He did Basic. But Serverless is good because you only get charged when you actually use the program.
![Agents_w_Sharepoint_Azure_Pricing](../images/Agents_w_Sharepoint_Azure_Pricing.png "Agents_w_Sharepoint_Azure_Pricing")
5. Image below, He then went back to the image under (3) and selected "Review + Create". Then Pressed "Create" at the bottom
![Agents_w_Sharepoint_Azure_Create_Search_Service](../images/Agents_w_Sharepoint_Azure_Create_Search_Service.png "Agents_w_Sharepoint_Azure_Create_Search_Service")
6. Image below, After doing step (5), he created the deployment
![Agents_w_Sharepoint_Azure_Search_Service_Deployment_Loading](../images/Agents_w_Sharepoint_Azure_Search_Service_Deployment_Loading.png "Agents_w_Sharepoint_Azure_Search_Service_Deployment_Loading")
7. Image below, After (6), he clicked the resource group: rg-ais-ncusharepoint-demo an it brought up the screen below:
![Agents_w_Sharepoint_SharePoint_resource_group_overview](../images/Agents_w_Sharepoint_SharePoint_resource_group_overview.png "Agents_w_Sharepoint_SharePoint_resource_group_overview")
8. Image below, after pressing "Create" in (7), he's creating in our same resource group, he searched "Foundry" to create a Foundry Resource
![Agents_w_Sharepoint_Azure_Marketplace_Search_Foundry](../images/Agents_w_Sharepoint_Azure_Marketplace_Search_Foundry.png "Agents_w_Sharepoint_Azure_Marketplace_Search_Foundry")
9. Image below is after step (8). In this image he then clicked "Create"
![Agents_w_Sharepoint_Azure_Marketplace_Search_Microsoft_Foundry](../images/Agents_w_Sharepoint_Azure_Marketplace_Search_Microsoft_Foundry.png "Agents_w_Sharepoint_Azure_Marketplace_Search_Microsoft_Foundry")
10. Image below, after clicking "Create" he is now Creating a Foundry Resource
![Agents_w_Sharepoint_Create_Foundry_Resource](../images/Agents_w_Sharepoint_Create_Foundry_Resource.png "Agents_w_Sharepoint_Create_Foundry_Resource")
11. Image below, after clicking "Review + Create" in (10)
![Agents_w_Sharepoint_SharePoint_Create_Foundry_Resource](../images/Agents_w_Sharepoint_SharePoint_Create_Foundry_Resource.png "Agents_w_Sharepoint_SharePoint_Create_Foundry_Resource")
12. Image below, he went back to Deployments for this resource group in Azure and you can see he has the searchservice and Foundry
![Agents_w_Sharepoint_SharePoint_Deployments](../images/Agents_w_Sharepoint_SharePoint_Deployments.png "Agents_w_Sharepoint_SharePoint_Deployments")
13. Image below, after the Foundry deployment was complete, he went to that page (I think he clicked the Foundry link in (12)). Then he clicked "Go to resource" on this page
![Agents_w_Sharepoint_Create_Foundry_Resource2](../images/Agents_w_Sharepoint_Create_Foundry_Resource2.png "Agents_w_Sharepoint_Create_Foundry_Resource2")
14. Image below, it then brought up this screen for a milisecond
![Agents_w_Sharepoint_demo](../images/Agents_w_Sharepoint_demo.png "Agents_w_Sharepoint_demo")
15. Image below, he went very quickly to this screen after (13). He went to the Microsoft Foundry Portal from the Azure Portal. He Selected "Build" in the top right
![Agents_w_Sharepoint_Foundry_Portal](../images/Agents_w_Sharepoint_Foundry_Portal.png "Agents_w_Sharepoint_Foundry_Portal")
16. Image below, After clicking "Build" it brought up this screen. We're going to deploy a couple models here. He clicked "Models" in the top left
![Agents_w_Sharepoint_Foundry_Models](../images/Agents_w_Sharepoint_Foundry_Models.png "Agents_w_Sharepoint_Foundry_Models")
17. Image below, In (16) he clicked "deploy base model" in the top right which brought us to the screen below
![Agents_w_Sharepoint_Foundry_Models_search](../images/Agents_w_Sharepoint_Foundry_Models_search.png "Agents_w_Sharepoint_Foundry_Models_search")
18. Image below, in 17 he searched "text-embedding-3-large" and it brought up this page. The embedding model is what's used to take data and create a vector representation so the data can be quickly searched for across AI Search w/in an index. LLMs allow us to take advantage of this when we're searching through text (that's converted to high dimensional vectors using things like text-embedding-3-large). Also used when we query our AI Search. It will convert our query to the same vector representation so it can be searched using the vector search to find the most relevant answers for us when it gives us back our data from AI Search
* He then clicked, "Deploy" in the top right and selected "Default settings"
![Agents_w_Sharepoint_Create_Foundry_text_embedding](../images/Agents_w_Sharepoint_Create_Foundry_text_embedding.png "Agents_w_Sharepoint_Create_Foundry_text_embedding")
19. Image below, he than said "While we're in here" so I'm not exactly sure where this page is, maybe it's just from the loading. He selected the Endpoint so he could add it to the environment variables.
![Agents_w_Sharepoint_Foundry_text_embedding_details](../images/Agents_w_Sharepoint_Foundry_text_embedding_details.png "Agents_w_Sharepoint_Foundry_text_embedding_details")

#### (18:00) He's updating the .env with the text embedding endpoint
FOUNDRY_CHAT_DEPLOYMENT=gpt-5.4-mini
FOUNDRY_EMBEDDING_DEPLOYMENT=text-embedding-3-large
FOUNDRY_EMBEDDING_MODEL=text-embedding-3-large

* He also updated the foundry resouce
AI_FOUNDRY_AI_SERVICES_URL=https://msf-ais-ncus-sharepoint-demo.services.ai.azure.com

* In the image below, he got the Foundry API Key and the project endpoint
![Agents_w_Sharepoint_Create_Foundry_API_Key](../images/Agents_w_Sharepoint_Create_Foundry_API_Key.png "Agents_w_Sharepoint_Create_Foundry_API_Key")

* He updated the FOUNDRY_PROJECT_ENDPOINT

* He then went back to Microsoft Foundry and clicked "Models" in the top left while talking about the LLM (gpt-5.4-mini). The LLM is the brain
![Agents_w_Sharepoint_Foundry_Models2](../images/Agents_w_Sharepoint_Foundry_Models2.png "Agents_w_Sharepoint_Foundry_Models2")

* After clicking Models (from above) it brought him to this page showing the deployed text embedding model.
![Agents_w_Sharepoint_Foundry_Models_deployments](../images/Agents_w_Sharepoint_Foundry_Models_deployments.png "Agents_w_Sharepoint_Foundry_Models_deployments")

* He then clicked "Models" in the image above and searched "gpt-5.4-mini"
![Agents_w_Sharepoint_Foundry_LLM_Models_Search](../images/Agents_w_Sharepoint_Foundry_LLM_Models_Search.png "Agents_w_Sharepoint_Foundry_LLM_Models_Search")

* After clicking "gpt-5.4-mini" it brought him to the image below and he selected "Deploy" in the top right and then selected "Default Settings"
![Agents_w_Sharepoint_Microsoft_Foundry_LLM_Model_Deploy](../images/Agents_w_Sharepoint_Microsoft_Foundry_LLM_Model_Deploy.png "Agents_w_Sharepoint_Microsoft_Foundry_LLM_Model_Deploy")

#### (18:41): back to the .env file
* Updating the AZURE_SEARCH_SERVICE_URL and AZURE_SEARCH_KEY
* Image below, he went to Azure Overview in the Azure Portal and clicked the resource group: "rg-ais-ncus-sharepoint-demo"
![Agents_w_Sharepoint_Azure_Overview2](../images/Agents_w_Sharepoint_Azure_Overview2.png "Agents_w_Sharepoint_Azure_Overview2")

* Image below, that opened up this and he clicked "ais-ais-ncus-sharepoint-demo" which is our Azure Search Resource
![Agents_w_Sharepoint_Azure_Portal_Overview_Resources](../images/Agents_w_Sharepoint_Azure_Portal_Overview_Resources.png "Agents_w_Sharepoint_Azure_Portal_Overview_Resources")

* (18:48) Image below, after clicking the AI Search Resource it opened the below and he copied the URL in the top right corner. He saved that as the **AZURE_SEARCH_SERVICE_URL**
![Agents_w_Sharepoint_AI_Search_Resource](../images/Agents_w_Sharepoint_AI_Search_Resource.png "Agents_w_Sharepoint_AI_Search_Resource")

* He went back to the Azure Portal (same image as above) and scrolled down to Security + Networking: Keys and that brought up the image below. He copied the Primary Admin Key and pasted that into the **AZURE_SEARCH_KEY**
![Agents_w_Sharepoint_Azure_Keys](../images/Agents_w_Sharepoint_Azure_Keys.png "Agents_w_Sharepoint_Azure_Keys")

### (19:32) App Registration (Note: He's still updating the .env file)
* The App Registration cretes a Service Principal (or identity) that will allow our AI Search Resource to create a data source that can have permissions to read the SharePoint library we have set up. For the SHAREPOIN_LIB_URL (in the .env) to be read by AI Search, we need credentials that have permissions to read the data in that SharePoint library.
    * Need an admin to consent to this
1. In the Azure Portal, he's in the same screen as the image above and goes to "Search" in the top and types "App Registrations" and goes to the image below. Here he clicked "New registration"
![Agents_w_Sharepoint_Azure_App_Registrations](../images/Agents_w_Sharepoint_Azure_App_Registrations.png "Agents_w_Sharepoint_Azure_App_Registrations")

2. In the image below, this is after clicking "New registration". He then clicked "Register" in the bottom left

![Agents_w_Sharepoint_App_Registration](../images/Agents_w_Sharepoint_App_Registration.png "Agents_w_Sharepoint_App_Registration")

3. After registering that, it brought him to the image below.

![Agents_w_Sharepoint_Registration](../images/Agents_w_Sharepoint_Registration.png "Agents_w_Sharepoint_Registration")

4. In the image in (3), he clicked "API permissions" and it brought him to API Permissions
* Right now he has a **Delegated** Permission. This means it uses the permissions from a user that exists on here. We want an application permission to be created. That is just a permission itself having authority, not tied to a user. He deleted the **Deletaged** permission and clicked "Add a permission"
![Agents_w_Sharepoint_Delegated_Permission](../images/Agents_w_Sharepoint_Delegated_Permission.png "Agents_w_Sharepoint_Delegated_Permission")

5. Image below shows after he delete the **Delegated** permission then clicked "Add a permission". He selected "Microsoft Graph"

![Agents_w_Sharepoint_add_permission](../images/Agents_w_Sharepoint_add_permission.png "Agents_w_Sharepoint_add_permission")

6. In the image above (5) he selected "Microsoft Graph" and it now looks like the below. This is where we'll find the AI Search Permissions. He selected **Application permissions**. This is run in the background and not signed into a user, it runs programatically. We want AI Serach to reach out to SharePoint on its own

![Agents_w_Sharepoint_add_permission_msft_graph](../images/Agents_w_Sharepoint_add_permission_msft_graph.png "Agents_w_Sharepoint_add_permission_msft_graph")

7. In the image above (6), he selected "Application permissions", then searched "files". He selected **Files.Read.All**. Then clicked "Add permissions"

![Agents_w_Sharepoint_application_permissions](../images/Agents_w_Sharepoint_application_permissions.png "Agents_w_Sharepoint_application_permissions")

8. After adding that, you can see it in the image below, he then went back to Add Permissions and added another **Application permissions** but this time he searched **Sites** and selected **Sites.Read.All**. Then he selected "Update permissions"

![Agents_w_Sharepoint_add_permission_sites](../images/Agents_w_Sharepoint_add_permission_sites.png "Agents_w_Sharepoint_add_permission_sites")

9. In the image below, he is granding admin consent for our app registration. You can see in the status he has not done that yet but needed to.

![Agents_w_Sharepoint_add_permission_admin_consent](../images/Agents_w_Sharepoint_add_permission_admin_consent.png "Agents_w_Sharepoint_add_permission_admin_consent")

10. After the permission was granted in (9), he then created a secret for our app registration. He want to "Manage" --> "Certificates & secrets" and clicked "New client secret". He input info into the Description then selected "Add"

![Agents_w_Sharepoint_App_Registration_Secret](../images/Agents_w_Sharepoint_App_Registration_Secret.png "Agents_w_Sharepoint_App_Registration_Secret")

11. After creating the secret (10), it brought him to this page and he copied the "Value"

![Agents_w_Sharepoint_add_secret](../images/Agents_w_Sharepoint_add_secret.png "Agents_w_Sharepoint_add_secret")

12. He then went to .env
* He updated **SHAREPOINT_APP_SECRET** with the copied item from the image above

13. (23:12) He now needs to update **SHAREPOINT_APP_ID** so he went back to Azure. He went to Overview (top left corner) because the App ID (called Application (client) ID) is there. He copied that and put it into **SHAREPOINT_APP_ID** in the .env file. He then said we need the tenant id, so he went back to this page and copied the Directory (tenant) ID and pasted that into **SHAREPOINT_TENANT_ID**

![Agents_w_Sharepoint_application_client_id](../images/Agents_w_Sharepoint_application_client_id.png "Agents_w_Sharepoint_application_client_id")

14. (23:38) .env: Object Names and Azure Resource Identifiers
* He said the Object Names were filled out and said we probably don't need the Azure Resource Identifiers

### (23:52): 01_setup_sharepoint_index.py
* 01_setup_sharepoint_index.py
    * The first 71 lines are comments and imports
    * Lines 76-93 are env variables we bring in
    * EMBED_DIMENSIONS = 3072
        * Dimensions of the vector
    * API_VERSION = os.getenv("SEARCH_API_VERSION", "2026-05-01-preview")
        * API version
    * credential =, index_client =, and indexer_client =
        * These are the clients themselves for the index and indexer
    * env variables are filled out so we can now create the resources for Azure AI Search
        * azure ai serach has 4 main resources
            1. index: The below is explaining how an index is created
                * def create_index()
                    * The index is what assigns the field names and where values are stored.
                        * fields: 
                            * SearchField
                                * uid
                                * snippet_parent_id: actual id of documents themselves
                                * snippet: pure raw content in the SharePoint documents (chunks)
                                * snippet_vector: vector representation - what's actually queried using vector querying
                            * main citation fields
                                * url
                                * title: title of a document we have or similar to the snippet_parent_id
                                * filepath
                                * url and filepath are the actual link to the SharePoint document.
                            * Fields are what are searched and used in an index
                        * vector_search:
                            * VectorSearch()
                                * profiles: VectorSearchProfile():
                                    * The way we set up VectorSearch
                                * algorithms: Using HnswAlgorithmConfiguration(): The specific alg for vector search
                                * vectorizers: The embedding that will be used to embed prompts that come in for the querying the Azure Ai Search Resource
                        * semantic_config: (26:10): SemanticConfiguration()
                            * Second step in AI Search. Calls Semantic ranker. Two steps: query data and get info or query data and do the second step called semantic re-ranking. All the data that comes back, the top docs, are re-ranked using this.
                            * What is the title and content fields in order to do the judgement. It looks at the title and snippet and decides what should be the top results
                        * index: SearchIndex()
                            * The index is created w/ the semantic ranker and vector search
            * 2. datasource (27:44)
                * def create_datasource()
                    * Specific to how we connect to sharepoint.
                    * The datasource is SharePoint.
                    * We're constructing a connecting_string from the env variables we set up. The Application Id, Application Secret are used. You'd need to fill out the form in order to use this indexer to create this data source.
            * 3. skillset (28:23)
                * def create_skillset()
                    * In Azure AI Serach allows an indexer to interpret data from a data source to properly put it into the index.
                    * Will have diff types of transformations and uniquness.
                    * SplitSkill(): (28:40)
                        * Chunks the documents
                        * We're doing it by pages
                    * embedding_skill:
                        * AzureOpenAIEmbeddingSkill():
                            * How we vectorize the chunks.
                            * Stored w/i the text_vector field within the index. The vectors themselves are within the text_vector field.
                    * index_projections:
                        * SearchIndexerIndexProjection():
                            * Help the indexer understand where the fields in an index can find the data within the skillset.
                                * It's called a document tree
                                    * Document tree is created by the indexer initially to help the data exist and it needs to be mapped to the index and the index projections helps us map where the data is so it can be aligned to the proper fields
                    * skillset:
                        * SearchIndexerSkillset():
                            * Create the skillset
            * 4. indexer (29:55)
                * def create_indexer()
                    * field_mappings:
                        * Very important for citations. "item_weburi" and "item_name". These "url", "filepath" and "title" are important. This allows us to click the specific file within SharePoint.
                        * indexer is actually going to tell the document treewhere the URL, file path, and title are. They're in this metadata SharePoint object item URI so that in the document tree they this web URI and this name now exist in this title file path and URL so that when the index projection actually takes place which happens after an indexer starts running then they know where to fill thesefields in an index which is in the URL title file path

### Running 01_setup_sharepoint_index.py (31:00)
1. Image below, Before running it he checked Azure and went to "Search Management" and checked "Indexes", "Indexers", "Data Sources", "Aliases" and "Skillsets" to confirm they were empty.

![Agents_w_Sharepoint_Search_Management](../images/Agents_w_Sharepoint_Search_Management.png "Agents_w_Sharepoint_Search_Management")

2. (31:25): He created a venv, activated it, installed his requirements.txt file. Then he ran 01_setup_sharepoint_index.py

![Agents_w_Sharepoint_running_01_setup_sharepoint_index](../images/Agents_w_Sharepoint_running_01_setup_sharepoint_index.png "Agents_w_Sharepoint_running_01_setup_sharepoint_index")

3. He then checked AI search resource: Now it shows the Skillsets, Indexers, etc.

4. Below is Indexers:

![Agents_w_Sharepoint_Search_Management_Indexers](../images/Agents_w_Sharepoint_Search_Management_Indexers.png "Agents_w_Sharepoint_Search_Management_Indexers")

5. Below is after clicking on "spkb-sharepoint-indexer". "Docs succeeded" is 3 because that's how many document he had

![Agents_w_Sharepoint_Search_Management_Indexers_success](../images/Agents_w_Sharepoint_Search_Management_Indexers_success.png "Agents_w_Sharepoint_Search_Management_Indexers_success")

6. Below is "Indexes"

![Agents_w_Sharepoint_Search_Management_Indexes](../images/Agents_w_Sharepoint_Search_Management_Indexes.png "Agents_w_Sharepoint_Search_Management_Indexes")

7. Below is after he clicked the Index and clicked "Search". This is the "Search explorer" tab. This pulls all the data. It's telling us there are 8 docuents (chunks). You can see the url, which takes us to the sharepoint documents. NOTE (he doesn't do this but says): You can also do an actual search here to see what your query would return. He could have typed, "How to make a donut" in the "Search" and it would have returned results

![Agents_w_Sharepoint_Search_Management_Indexes_Search](../images/Agents_w_Sharepoint_Search_Management_Indexes_Search.png "Agents_w_Sharepoint_Search_Management_Indexes_Search")

8. In the image below, he clicked "Fields". He set the Field name "snippet_vector" (which is the vector field) to Retrievable and showed what Search explorer looks like and it added the vector. You can see it added the "snippet_vector". **NOTE: OBVIOUSLY WHEN YOU'RE QUERYING YOU WANT TO INCLUDE THE VECTOR FIELD AS WELL BECAUSE THAT'S WHAT'S USED TO DO THE VECTOR SEARCH ITSELF**

![Agents_w_Sharepoint_Search_Management_Indexes_Search_snippet_vector](../images/Agents_w_Sharepoint_Search_Management_Indexes_Search_snippet_vector.png "Agents_w_Sharepoint_Search_Management_Indexes_Search_snippet_vector")

### Create a msft foundry Connection to our ai search resource then we can connect to a foundry agent (33:32)
1. He's in Foundry and clicked "Operate"

![Agents_w_Sharepoint_Foundry_home](../images/Agents_w_Sharepoint_Foundry_home.png "Agents_w_Sharepoint_Foundry_home")

2. Below is what "Operate" looks like

![Agents_w_Sharepoint_Foundry_Operate_Overview](../images/Agents_w_Sharepoint_Foundry_Operate_Overview.png "Agents_w_Sharepoint_Foundry_Operate_Overview")

3. Below is after clicking "Admin" in (2)

![Agents_w_Sharepoint_Foundry_Operate_Admin](../images/Agents_w_Sharepoint_Foundry_Operate_Admin.png "Agents_w_Sharepoint_Foundry_Operate_Admin")

4. Below is after clicking "prj-ais-ncus-sharepoint-demo" in (3)

![Agents_w_Sharepoint_Foundry_Operate_Admin_project](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project")

5. Below is after clicking "Connected resources". Currently there are no connections.

![Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources")

6. Below is after clicking "Add connection".

![Agents_w_Sharepoint_Foundry_Operate_Admin_project_add_connection](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project_add_connection.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project_add_connection")

7. Below is after selecting "Azure AI Search" in the image above. Did Auth Type: API Key because that creates a new connection

![Agents_w_Sharepoint_Foundry_Operate_Admin_project_create_new](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project_create_new.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project_create_new")

8. Below is when you toggle to "Connect Manually". 
    * He got the "Endpoint" from the .env file (AZURE_SEARCH_SERVICE_URL): https://ais-ais-ncus-sharepoint-demo.search.windows.net
    * He got from the "API Key" from the .env file (AZURE_SEARCH_KEY): IR9jkFu2qWUMBRXTs5xckeKshcX1Ba7spL7Wgu7j5AzSeB5wm3g
    * He got the "Connection Name" from the .env file (SPKB_CONNECTION_NAME): spkb-search-connection

![Agents_w_Sharepoint_Foundry_Operate_Admin_project_connect_manually](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project_connect_manually.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project_connect_manually")

9. Below is after pressing Connect in the above image. Now we have a connection

![Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources_2](../images/Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources_2.png "Agents_w_Sharepoint_Foundry_Operate_Admin_project_connected_resources_2")

10. Below he's in Agents and adding a new agent

![Agents_w_Sharepoint_Foundry_Agent_Build_Agent](../images/Agents_w_Sharepoint_Foundry_Agent_Build_Agent.png "Agents_w_Sharepoint_Foundry_Agent_Build_Agent")

11. Below is creating an agent. He named it "sharepoint-agent-azure-ai-search-tool" and pressed "Create and open playground". He said we're going to connect directly to the Azure AI Serach Tool for this agent

![Agents_w_Sharepoint_Foundry_Agent_Build_Agent_create](../images/Agents_w_Sharepoint_Foundry_Agent_Build_Agent_create.png "Agents_w_Sharepoint_Foundry_Agent_Build_Agent_create")

12. Below is after connecting. NOTE: He removed the websearch, which is a default tool.

![Agents_w_Sharepoint_Foundry_Agent_2](../images/Agents_w_Sharepoint_Foundry_Agent_2.png "Agents_w_Sharepoint_Foundry_Agent_2")

13. In the README.md he has instructions under "Agent 1: Azure AI Search tool (direct to the index)". He added those under "Instructions" and clicked save

![Agents_w_Sharepoint_Foundry_Agent_Instructions](../images/Agents_w_Sharepoint_Foundry_Agent_Instructions.png "Agents_w_Sharepoint_Foundry_Agent_Instructions")

14. Below he's adding Tools (35:48)

![Agents_w_Sharepoint_Foundry_Agent_Adding_Tools](../images/Agents_w_Sharepoint_Foundry_Agent_Adding_Tools.png "Agents_w_Sharepoint_Foundry_Agent_Adding_Tools")

15. Below is after selecting "Add Tool" in the image above (14). He selects Azure AI Search here

![Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Select](../images/Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Select.png "Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Select")

16. Immediately after selecting "Azure AI Search" it bring up the screen below. We can connect to only one index. We'll choose the connection and then the one index will be created. This is the connection.

![Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index](../images/Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index.png "Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index")

17. The image below is the index. He then pressed "Add"

![Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index_2](../images/Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index_2.png "Agents_w_Sharepoint_Foundry_Agent_Adding_Tools_Connect_Azure_AI_Search_Index_2")


18. The image below shows him testing it. He asked two questions and it returned an answer and citation

![Agents_w_Sharepoint_Foundry_Agent_Q_and_A](../images/Agents_w_Sharepoint_Foundry_Agent_Q_and_A.png "Agents_w_Sharepoint_Foundry_Agent_Q_and_A")

#### Checking to see how the title and url come back

19. He selected "Traces" and it showed the image below. 

![Agents_w_Sharepoint_Foundry_Agent_Traces](../images/Agents_w_Sharepoint_Foundry_Agent_Traces.png "Agents_w_Sharepoint_Foundry_Agent_Traces")

20. After selecting "Connect" to connect to App Insights resources to enable tracing. Created a new application insights resource. This allows us to see the trace of how the tools are executed and the actual document data that comes back when Azure AI Search is queried by the agent.

![Agents_w_Sharepoint_Foundry_Agent_Traces_Monitor_settings](../images/Agents_w_Sharepoint_Foundry_Agent_Traces_Monitor_settings.png "Agents_w_Sharepoint_Foundry_Agent_Traces_Monitor_settings")

21. (37:15) Went back to the playgound (this is Microsoft Foundry) and asked another question

![Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2](../images/Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2.png "Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2")

22. He clicked "Traces" (you can see him about to click that in (21) image above)

![Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces](../images/Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces.png "Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces")

23. Below is what happens after he clicked the Trace

![Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_2](../images/Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_2.png "Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_2")

24. Below, he clicked the Execute Tool (on the left top under "Chat") and on the right you can see the documents that come back
* id: is the document id in the AI Search Resource. This is what's in the index.
* content: The content that's coming back (snippet or chunk of data)
* filepath, title, url: (not in screenshot)

![Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_3](../images/Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_3.png "Agents_w_Sharepoint_Foundry_Agent_Q_and_A_2_Traces_3")

### At this point you have an Agent in MSFT Foundry connected to an AI Search Tool
38:35: At this point you have an agent that's in msft foundry that's connected to an ai serach tool that can call data from Sharepoint and produce citations in this oconveration state. You'd be ready now if you wanted to call this agent in code and put it in a backend service which then is called by some front end UI in order to deploy this agent. and put it in a ui so it couuld be called.
* NOTE: Image below is not showing: before running the sample do: pip install azure-ai-projects>=2.1.0

![Agents_w_Sharepoint_Foundry_Agent_code](../images/Agents_w_Sharepoint_Foundry_Agent_code.png "Agents_w_Sharepoint_Foundry_Agent_code")

# End
---

## Setting Up in Foundry IQ and not just the direct Azure AI search resource (39:09)
* **Sometimes you want to have multiple different sources that you're querying at once and NOT just one**
* Need to do something else for the citations
* This example shows: Use MSFT Foundry Agent connecting to Foundry IQ that has a knowledge base and a knowledge source where the knowledge source is connected to your SharePoint index that's indexed data from SharePoint.

### 02_foundryiq_kb_ks.py
* Creates a knowledge base and knowledge source. Knowledge sources are required to create knowledge bases (duh, makes sense).
* def create_knowledge_base()
    * knowledge base is always the basic thing that you need to have for any Foundry IQ connection that you're going to set up with Microsoft Foundry. 
    * So, Microsoft Foundry, if it's going to use Foundry IQ in order to query documents, it needs to have a knowledge base where the knowledge base then has multiple knowledge sources. 
    * The knowledge base could use an agent to summarize data that it gets back from all of the different knowledge sources. You can even give it extra context to decide how to query the different knowledge sources. We're going to be extremely basic with the way that we set up our knowledge base and knowledge source. basically just trying to simulate the exact same thing with our direct search tool, but we're just going to use the knowledge base and knowledge source so you can see how that worked.
* def create_knowledge_source():
    * In order to set up the citations now because the fields that come back from the knowledge source have to know what fields to share with the agent that's querying Foundry IQ is that we have this special field called source_data_fields
        * source_data_fiields
            * We're able to tell the agent in this source data fields this is where our fields that have citation info exist so that when the agent calls Foundry IQ and it gets information from data in this knowledge source, the knowledge source will share these specific fields and the agent will know these are the citation fields when we get information or documents from this knowledge source. 

### Showing us Where it Exits in Foundry
1. In the image below he should us Microsoft Foundry and clicked "Knowledge". There's nothing in there, just our "Connection". NOTE: You could also create a knowledge base in the portal but you don't have the functionality in the portal to specify in a knowledge source the data source fields, like you can with the code, so the citations wouldn't work

![Agents_w_Sharepoint_Foundry_Knowledge_Empty](../images/Agents_w_Sharepoint_Foundry_Knowledge_Empty.png "Agents_w_Sharepoint_Foundry_Knowledge_Empty")

### Went to the terminal and ran 02_foundryiq_kb_ks_setup.py

1. Image below is running the python code

![Agents_w_Sharepoint_Foundry_Running_02_code](../images/Agents_w_Sharepoint_Foundry_Running_02_code.png "Agents_w_Sharepoint_Foundry_Running_02_code")

2. Image below is Knowledgebase in Foundry

![Agents_w_Sharepoint_Foundry_Knowledge_Knowledgebase](../images/Agents_w_Sharepoint_Foundry_Knowledge_Knowledgebase.png "Agents_w_Sharepoint_Foundry_Knowledge_Knowledgebase")

3. Image below is after clicking on the Knowledgebase link
* In the Knowledgebase you can specify:
    * Chat Completions Model: LLM that is the reasoning brain - like GPT 5.1
    * Retrieval Reasoning Effort: How much effort you want that model to put into querying info
        * Minimal: You're not using a model
        * Low/Medium: Have to choose a model
    * Output Mode:
        * Answer Synthesis: AI model would take all the queried information from the different knowledge sources and synthesize the data
        * Extractive Data: 
    * Retrieval Instructions: U to decide how to retrieve information where if you want the AI model to specify certain things to keep in mind related to the knowledge sources
        * Left blank and it tries to query the knowledge sources based on the knowledge sources themselves.

![Agents_w_Sharepoint_Foundry_Knowledgebase](../images/Agents_w_Sharepoint_Foundry_Knowledgebase.png "Agents_w_Sharepoint_Foundry_Knowledgebase")

4. Image below, he clicked the bottom link "spkb-sharepoint-knowledgesource
* Note: You can add more info to the description to add context about the knowlege source. This description would help guide the agent so you could add what's in the knowledge source.
    * Help you guide the brains for querying information from Foundry IQ on when to choose this knowledge source

![Agents_w_Sharepoint_Foundry_Knowledgebase_knowledgesource](../images/Agents_w_Sharepoint_Foundry_Knowledgebase_knowledgesource.png "Agents_w_Sharepoint_Foundry_Knowledgebase_knowledgesource")

5. Then he went to Agents and selected "New agent"

![Agents_w_Sharepoint_Foundry_Agents_Create_new](../images/Agents_w_Sharepoint_Foundry_Agents_Create_new.png "Agents_w_Sharepoint_Foundry_Agents_Create_new")


6. After selecting "New agent", then "Build agent" to create an agent he got this screen

![Agents_w_Sharepoint_Foundry_Agents_Create_new_agent](../images/Agents_w_Sharepoint_Foundry_Agents_Create_new_agent.png "Agents_w_Sharepoint_Foundry_Agents_Create_new_agent")

7. He then went to the README and copied lines 129 to 134 under "Agent 2: Foundry IQ Knowlege base"
* The citation format is a little bit different because for this we we want to specify the  reference data that's going to be within what comes back from Foundry IQ not, necessarily just the fields that are recognized by Microsoft Foundry within the AI Search Tool directly.
    * NOTE: The data comes back differently when using Foundry IQ vs Azure AI Search Tool directly so we need to guide the information to be referenced slightly differently too.
* He copied and pasted that into "Instructions"

![Agents_w_Sharepoint_Foundry_Agents_Create_new_Instructions](../images/Agents_w_Sharepoint_Foundry_Agents_Create_new_Instructions.png "Agents_w_Sharepoint_Foundry_Agents_Create_new_Instructions")

8. He then selected "Knowldge" and added a connection to Foundry IQ (note he's not using Azure AI Search tool)

![Agents_w_Sharepoint_Foundry_Agents_Create_new_Knowledge](../images/Agents_w_Sharepoint_Foundry_Agents_Create_new_Knowledge.png "Agents_w_Sharepoint_Foundry_Agents_Create_new_Knowledge")

9. Below image, we see we have a connection to our Azure AI Search resource, spkb-search-connection and now we're connecting to the Knowledge base we just created

![Agents_w_Sharepoint_Foundry_Agents_Create_connect_foundry_iq](../images/Agents_w_Sharepoint_Foundry_Agents_Create_connect_foundry_iq.png "Agents_w_Sharepoint_Foundry_Agents_Create_connect_foundry_iq")

10. NOTE: We already have App Insights set up. He asked it "What types of sourdoughs do you sell?"

![Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A](../images/Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A.png "Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A")

11. Below he clicked "Traces" and it brought us to this image below

![Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces](../images/Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces.png "Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces")

12. He clicked the link and it brough us to this image below
* The retrieved document have the content, utl, title, filepath, snippet all returned from the knowledge base

![Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces_2](../images/Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces_2.png "Agents_w_Sharepoint_Foundry_Agents_Foundry_IQ_Q_and_A_traces_2")

#### You can deploy this agent now to some backend server with a front-end UI and you'd be able to add in new knowledge sources if you want to get more complex.