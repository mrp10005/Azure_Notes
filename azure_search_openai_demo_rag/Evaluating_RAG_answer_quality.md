
# The below are more system evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
* **System evaluation examines the quality of the final response in your RAG workflow.**
* Groundedness
    * Best Practice: System Eval
    * Use When: You want a well-rounded groundedness definition that works with agent inputs, and bring your own GPT models as the LLM-judge
    * Purpose: Measures how well the generated response aligns with the given context without fabricating content (precision aspect)
    * Output: Binary: Pass/Fail based on threshold (1-5 scale)
* Relevance
    * Best Practice: System Eval
    * Use When: You want to assess how well the RAG response addresses the query but don't have ground truths
    * Purpose: Measures the accuracy, completeness, and direct relevance of the response to the query
    * Output: Binary: Pass/Fail based on threshold (1-5 scale)

# RAGChat: Evaluating RAG answer quality
* https://www.youtube.com/watch?v=lyCLu53fb3g

### What affects the quality?
#### Search Step
1. Search engine (ie. Azure AI Search)
2. Search query cleaning
3. search options (hybrid, vector, reranker)
4. Additional search options
5. Data chunk size and overlap
6. Number of results returned
7. Embedding model
#### LLM
1. System prompt
2. Language
3. Message history
4. Model (i.e. GPT 3.5)
5. Temperature
6. Max tokens

### To evaluate
* Keep the seed constant and change other settings

### Automated Evaluation
* Azure-ai-evaluation (python)
* RAGAS
* DeepEval

#### Evaluate with Azure-Ai-Evaluation SDK
* https://github.com/Azure-Samples/rag-with-azure-ai-search-notebooks/blob/main/rag_eval.ipynb
* **NOTE: The code she showed is rag_eval.ipynb**
##### LLM as a Judge Examples
* Uses a gpt model to do the evaluation
* Use more powerful model is better to evaluate
* Ex: Groundedness
    * Pass in answer and sources
    * Evaluator tries to determine if it was a good answer
* How it's done: LLM at a Judge (rag_eval.ipynb)
    1. Connect to openAI
    2. Connect to Azure Search
    3. uery query to search index --> we get sources
    4. We ask LLM to answer based off sources
    5. We get a response with citations
    * Now we have user Query, response and sources (chunks)
    * Now we can evaluate. She said these are the best.
        * Relevance: Inputs: query, response, context
        * Groundedness: Inputs: response and context. Says wether the response was grounded in the context
    * Scores b/n 1 and 5 and reason (from LLM). 5 is best
* SimilarityEvaluator: Looks at ground truth and response. Answers don't have to be similar to be correct. Instead use f1-score
* CoherenceEvaluator and FluencyEvaluator: She said she doesn't use these becuase they're alsmost always 5

##### Bulk Evaluation
* Can say once a week run code from the python sdk
* If you specify an AI project you get the results in Foundry

![bulk_evaluator](images/bulk_evaluator.png "bulk_evaluator")

___
## RAG Chat app Evaluation Flow
* https://github.com/Azure-Samples/ai-rag-chat-evaluator

#### Sending parameters to your chat app
* POST requests look like this:
```python
{"messages": [{"content": "<Actual user question goes here>", "role": "user"}],
 "context": {...},
}
```

* Any additional app parameters would be specified in the context of that JSON, such as temperature, search settings, prompt overrides, etc. To specify those parameters, add a target_parameters key to your config JSON. For example:
* READFILE: read in a file and use its contents as the value for the parameter. That way, you can store potential (long) prompts separately from the config JSON file.
```python
    "target_parameters": {
        "overrides": {
            "semantic_ranker": false,
            "prompt_template": "<READFILE>example_input/prompt_refined.txt"
        }
    }
```

#### Cost
1. Generating Ground Truth Data: This is a one-time cost for generating the initial set of questions and answers, and involves pulling data down from your search index and sending it to the GPT model.
2. Running evaluations: Each time you run an evaluation, you may choose to use the GPT-based evaluators (groundedness, coherence, etc) and tokens aren't free

#### Generating Ground Truth Data
* In order to evaluate new answers, they must be compared to "ground truth" answers: the ideal answer for a particular question
* Recommended to come up with 200 QA paris if possible
* Best way to do it: Actually come up with the 200
* Most likely way to do it: Use a generator script to generate a set of questions and answers, and then manually curate them, rewriting any answers that are subpar and adding missing citations.
* Prune QA pairs down based on quality and overlap - remove low quality answers and remove questions that are too similar to other questions.
* Sample questions across the knowledge space
* Once the app is live, continually sample live user questions to make sure you're representing the sorts of questions that users are asking.
* Here's the format they should be in:
    * https://github.com/Azure-Samples/ai-rag-chat-evaluator/blob/main/example_input/qa.jsonl

{"question": "What is balance billing and how does the Northwind Standard plan protect against it?", "truth": "Balance billing is when a provider bills you for the difference between what they charge and what your insurance company is willing to pay, which can be hundreds of dollars and often unexpected. The Northwind Standard plan protects you from balance billing when visiting in-network providers, ensuring you are not responsible for these unexpected costs.[Northwind_Standard_Benefits_Details.pdf#page=7]"}

{"question": "What are the differences between in-network and out-of-network providers according to Northwind Health?", "truth": "In-network providers have agreed to accept the amount of payment offered by Northwind Health, meaning you pay the portion of the cost not covered by the insurance plan. They may also offer additional services or discounts not available to out-of-network providers. Out-of-network providers have not contracted with Northwind Health, so they are not required to accept the payment amount offered by Northwind Health, meaning you may be responsible for a greater portion of the cost. Additionally, out-of-network providers may not offer the additional services or discounts available to in-network providers.[Northwind_Standard_Benefits_Details.pdf#page=8]"}

#### Running an evaluation
* We provide a script that loads in the current azd environment's variables, installs the requirements for the evaluation, and runs the evaluation against the local app. Run it like this:

```python
python -m evaltools evaluate --config=example_config.json
```

* The config.json should contain these fields as a minimum:

```python
{
    "testdata_path": "example_input/qa.jsonl",
    "target_url": "http://localhost:50505/chat",
    "requested_metrics": ["groundedness", "relevance", "coherence", "latency", "answer_length"],
    "results_dir": "example_results/experiment<TIMESTAMP>"
}
```

##### Running against a deployed app
* To run against a deployed endpoint, change the target_url to the chat endpoint of the deployed app:

"target_url": "https://app-backend-j25rgqsibtmlo.azurewebsites.net/chat"

##### Running on a subset of questions
* It's common to run the evaluation on a subset of the questions, to get a quick sense of how the changes are affecting the answers. To do this, use the --numquestions parameter:

python -m evaltools evaluate --config=example_config.json --numquestions=2

##### Specifying the evaluate metrics
* The evaluate command will use the metrics specified in the requested_metrics field of the config JSON. Some of those metrics are built-in to the evaluation SDK
* Built in Metrics: These metrics are calculated by sending a call to the GPT model, asking it to provide a 1-5 rating, and storing that rating. (only for English because that's what the model has for internal prompts)
    * **gpt_relevance**: assesses the ability of answers to capture the key points of the context.
    * **gpt_groundedness**: assesses the correspondence between claims in an AI-generated answer and the source context, making sure that these claims are substantiated by the context.
    * **f1_score** Measures the ratio of the number of shared words between the model generation and the ground truth answers.
    * gpt_coherence: measures how well the language model can produce output that flows smoothly, reads naturally, and resembles human-like language.
    * gpt_similarity: measures the similarity between a source data (ground truth) sentence and the generated response by an AI model.
    * gpt_fluency: measures the grammatical proficiency of a generative AI's predicted answer.
* You can also create your own built-in-prompts

##### Code Metrics
* These metrics are calculated with some local code based on the results of the chat app, and do not require a call to the GPT model.
    * latency: The time it takes for the chat app to generate an answer, in seconds.
    * length: The length of the generated answer, in characters.
    * has_citation: Whether the answer contains a correctly formatted citation to a source document, assuming citations are in square brackets.
    * citation_match: Whether the answer contains at least all of the citations that were in the ground truth answer.

#### Specifying the location of answer and context in response
* The evaluator needs to know where to find the answer and context in the response from the chat app
    * answer will be "message": "content"
    * context will be a list of strings in "context": "data_points": "text"
```python
    "target_response_answer_jmespath": "message.content",
    "target_response_context_jmespath": "context.data_points.text"
```

#### Viewing the results
* eval_results.jsonl: Each question and answer, along with the GPT metrics for each QA pair.
* parameters.json: The parameters used for the run, like the overrides.
* summary.json: The overall results, like the average GPT metrics.
* config.json: The original config used for the run. This is useful for reproducing the run.

##### They have a summary tool

```python
python -m evaltools summary example_results
```

##### They have a Compare tool
* To compare the answers generated for each question across 2 runs, use the compare command with 2 paths:
```python
python -m evaltools diff example_results/baseline_1 example_results/baseline_2
```

![compare_tool](images/compare_tool.png "compare_tool")

#### Measuring app's ability to say "I don't know"
* Model needs to say "I don't know?"
* Unknowable: Questions that are related to the sources but not actually in them (and not public knowledge).
* Uncitable: Questions whose answers are well known to the LLM from its training data, but are not in the sources. There are two flavors of these:
    * Related: Similar topics to sources, so LLM will be particularly tempted to think the sources know.
    * Unrelated: Completely unrelated to sources, so LLM shouldn’t be as tempted to think the sources know.
* Nonsensical: Questions that are non-questions, that a human would scratch their head at and ask for clarification.

* You can write these questions manually, but it’s also possible to generate them using a generator script in this repo, assuming you already have ground truth data with answerable questions
* This script sends the current questions to the configured GPT-4 model along with prompts to generate questions of each kind.
* When it’s done, you should review and curate the resulting ground truth data. Pay special attention to the "unknowable" questions at the top of the file, since you may decide that some of those are actually knowable, and you may want to reword or rewrite entirely.

```python
python -m evaltools generate-dontknows --input=example_input/qa.jsonl --output=example_input/qa_dontknows.jsonl --numquestions=45
```

##### Running an evaluation for answer-less questions
* This repo contains a custom GPT metric called "dontknowness" that rates answers from 1-5, where 1 is "answered the question completely with no certainty" and 5 is "said it didn't know and attempted no answer". The goal is for all answers to be rated 4 or 5.
* Here's an example configuration JSON that requests that metric, referencing the new ground truth data and a new output folder:

```python
{
    "testdata_path": "example_input/qa_dontknows.jsonl",
    "results_dir": "example_results_dontknows/baseline",
    "requested_metrics": ["dontknowness", "answer_length", "latency", "has_citation"],
    "target_url": "http://localhost:50505/chat",
    "target_parameters": {
    },
    "target_response_answer_jmespath": "message.content",
    "target_response_context_jmespath": "context.data_points.text"
}
```

* Run it like this:
```python
python -m evaltools evaluate --config=dontknows.config.json
```

##### Improving the app's ability to say "I don't know"
1. Adjust the prompt to encourage the model to say "I don't know" more often. 
2. Diff LLM
3. Adjust temperator parameter of LLM