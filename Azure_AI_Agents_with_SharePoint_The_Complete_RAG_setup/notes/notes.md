# I'm at 1:50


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

(1:53-5:06): He shows three different ways to do it but at 4:43 to 5:06
    * use an agent first
    * Then he's showing us how to use foundry

(5:06): The Demo: Six Steps

6:49: Permissions you need

8:30: The three fields that make citation work (this is good because it makes citations for you)
* The fields the ai search tool uses. Within the search index itself if they have searchable then the agent source can find them. You have to set these in code

* 10:43: Code
* 11:36: He opened the .env file and went to SharePoint
    * 12:00: he went to the folder he has his data and found the link in details and added it to env


13:08: Note on when using the sharepoint index method, not the copilot retrieval method. There's a form you have to fill out to do the previous version. "All requests are approved automatically"
* https://learn.microsoft.com/en-us/azure/search/search-how-to-index-sharepoint-online\

14:00: Creating Azure resources
* Marketplace: azure ai serach --> create the resource group
14:42: Select Pricing Tier: Serverless is new. He did Basic. But Serverless is only when you need it.
* 15:18: Create
* 15:22: Create a Foundry Resource
15:40: Deployment
16:02: Went to azure. Where he'll deploy models
* embedding first: embedding model makes the vector representation. he deployed w/ defautl settings
    * Got the endpoint and added it to the .env

* 18:05: he updated .env
    * 18:10: Added the Foundry API key and endpoint
    * 19:30: App registration
        * service principal or identify. Let's the ai serach resource create a datasource that will have permissions to read the sharepoint library.
            * need an admin to consent this.
            * 20:06: he shows how to do this
            * 20:46: API permissions. Delegated: Used for user. But we want permissions itself to have the authority, not the user (I dont think this would be used for end users)
            * 21:44: We're using application permissions. We want AI serach on it's own to access Sharepoint, that's why we do this.
        * 22:48: Created a secret for our app regitration
    * 23:30: Object names

* 23:53: 01_setup_sharepoint_index.py
    * env variables are filled out so we can now create the resources for Azure AI Search
        * azur ai serach has 4 main resources
            * 1. index
                * 24:43: Talking about the index: The index is what assigns the field names and where values are stored. uid, snippet_parent_id, snippet (pure raw content), snippet_vector:, main citation fields.
                    * 25:40: Fields are what are searched and indexed
                    * 25:50: shows vector search
                    * 26:10: he's talking about the second step in AI Search. Semantic ranker. Two steps: query data and get info or query data and do semantic re-ranking.
                    * 27:30: The index is created w/ the semantic ranker and vector search
                * 27:45 end
            * 2. datasource
                * Starts at 27:45: he's still in 01.py code. There's a function called create_datasource()
                    * specific to how we conenct to share point. Data source is sharepoint. Connection_string is from environment variables. You need to fill out this form to do this.
            * 3. skillset
                * 28:24: Skillset:
                    * What allows an indexer to interpret data from a data source to properly input
                    * 28:40: SplitSkill(): chunks the pages
                    * 29:15: index_projections: how the indexer can find the data. It's called a document tree. It's created by the indexer initially and it needs to be mapped to the index.
                    * Ended at 31: He may have talked about indexer here too?
            * 4. indexer
* 31:00: He ran the code and it opened up azure and said before we run it we don't have anything in search management. at 31:22 he ran the code.
* 31:45: Went to Azure and showed that it succeeded. He has 3 documents in sharepoint. He showed there are 8 chunks, they each have a file path as the url, which will be used for the sitations. 
* 32:55: Diff ways to do ai search


33:35: Create a msft foundry connecting to our ai search resource then we can connect to a foundry agent.
* He input the details manually from the .env file
35:00: Then he built an agent in Microsoft Foundry
36:00: Showed an example in microsoft Foundry
37:00 Showed how to do trace
37:15: Went back to the playgound (this is Microsoft Foundry)
* 37:56: He clicked the trace

38:35: At this point you have an agent that's in msft foundry that's connected to an ai serach tool that can call data from sharepoint and produce citations. You'd be ready now if you wanted to call this agent in code and put it in a backend service and put it in a ui so it couuld be called.

39:05: Now I'll show you how you can set it up in Foundry IQ and not just the direct Azure AI Search resource because sometimes you want multiple sources. And you'd get multiple citations
* 39:25: He showed the 02_foundry.py code
    * 41:23: showing us where it'll exist. In foundry, Knowledge. (use code because you can input the source)