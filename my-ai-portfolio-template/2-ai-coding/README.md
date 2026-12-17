2 - AI Coding

Author: Lathish Varma
Course: Generative AI Module, SIST Phase 3 Technical Training

This folder demonstrates how I use AI for coding: calling AI models from Python, understanding how language models process text, and using AI to identify and fix real bugs in my own project.

1. Folder Contents
File	Type	Description
GenAI_foundations (1).ipynb	Notebook	Tokenizer demonstration: GPT-2 converts "Generative AI is Amazing" into 5 token IDs.
Groq_bot.ipynb	Notebook	Python code that calls the Groq API using the openai/gpt-oss-120b model and displays the response.
bug-fix.md	Documentation	Explains two bugs found and fixed, including the problems, evidence, solutions, tests, and lessons learned.
bug_demo.py	Python Script	Demonstrates the Markdown-fenced JSON and unnormalized day-name bugs before and after fixing them.
README.md	Documentation	Guide explaining the project files, implementation, and execution steps.
2. Notebook 1: GenAI Foundations (Tokenizer)

Goal: Understand that a language model does not directly read words like humans. Instead, it processes numbers called tokens.

Library Used: transformers (Hugging Face)

Python Code
python
from transformers import AutoTokenizer

# Load the GPT-2 tokenizer
tok = AutoTokenizer.from_pretrained("gpt2")

# Input text
text = "Generative AI is Amazing"

# Convert text into token IDs
ids = tok.encode(text)

# Display token IDs
print(ids)


What I learned:

Tokenizers convert text into numerical token IDs.
Language models process these token IDs instead of directly processing ordinary text.
Tokenization is an important first step in how language models understand and generate text.
3. Notebook 2: Groq Chatbot (API Call)

Goal: Call a large language model directly from Python instead of using a chat website.

Libraries Used: groq, google.colab

How the Code Works
Step	Code	Meaning
1	userdata.get("GROQ_API_KEY")	Reads the API key from Google Colab Secrets.
2	!pip install groq	Installs the Groq Python library.
3	from groq import Groq	Imports the Groq client.
4	client = Groq(api_key=key)	Creates a client using the API key.
5	client.chat.completions.create(...)	Sends a question to the selected AI model.
6	print(chat_completion.choices[0].message.content)	Displays the model's response.

Model Used: openai/gpt-oss-120b

Question Sent to the Model:

"Explain the importance of fast language models"

Result:

The model generated a formatted explanation with headings and a table describing why speed matters for language models, including user experience and computational cost.

What I Learned
An AI API call contains a model name and a list of messages.
Each message contains a role and content.
The generated response can be accessed using choices[0].message.content.
API keys must remain secret. They should be stored in Google Colab Secrets or environment variables rather than directly inside code uploaded to GitHub.
4. Bugs Found and Fixed

Project: 4-mini-project (Social Media Engagement Studio)

I identified and fixed two bugs in my mini-project and tested the solutions.

Bug 1: Markdown-Fenced JSON

Problem:

The AI model sometimes returns valid JSON wrapped inside Markdown code fences:

json
{
  "idea": "Create an engaging social media post"
}


Using json.loads() directly on the complete response causes a JSON parsing error because the Markdown code fences are not valid JSON.

Fix:

Implemented parse_ideas_json() in app.py to:

Remove Markdown code fences.
Extract the outer JSON object.
Parse the cleaned JSON response.

Test: Run python bug_demo.py to compare the BEFORE and AFTER results.

Bug 2: Unnormalized Day_of_Week

Problem:

Day names containing lowercase letters or extra spaces, such as " monday ", do not match the values in DAYS_OF_WEEK.

As a result, some records are excluded from the chart.

Fix:

Normalized the Day_of_Week column using:

python
df["Day_of_Week"] = (
    df["Day_of_Week"].str.strip().str.title()
)


This:

Removes unnecessary spaces.
Converts day names into title case.
Ensures consistent grouping and chart reindexing.

Test: Run python bug_demo.py to verify the BEFORE and AFTER results.

Full Documentation: bug-fix.md

5. How to Run Everything
A. Running the Notebooks in Google Colab
Open Google Colab: https://colab.research.google.com/
Upload the required .ipynb notebook or open it from GitHub.
For Groq_bot.ipynb:
Click the key icon in the left sidebar.
Add a secret named GROQ_API_KEY.
Enter your API key from https://console.groq.com/keys.
Enable notebook access.
Run the notebook cells from top to bottom using Shift + Enter.

For the GenAI Foundations notebook:

If the transformers library is missing, install it using:

python
!pip install transformers

B. Running the Bug Demo on Your Computer

Make sure Python is installed.

Open your terminal and execute:

bash
cd my-ai-portfolio-template/2-ai-coding

# Install the required library
pip install pandas

# Run the bug demonstration
python bug_demo.py


The script demonstrates the bugs before and after applying the fixes.

6. Troubleshooting
Problem	Solution
GROQ_API_KEY not found in Colab	Add the API key to Colab Secrets and enable notebook access.
ModuleNotFoundError: groq	Run pip install groq in the notebook.
ModuleNotFoundError: transformers	Run pip install transformers in the notebook.
ModuleNotFoundError: pandas	Run pip install pandas in your terminal.
JSON parsing error in app.py	Ensure that parse_ideas_json() is used instead of directly calling json.loads() on the raw model response.
Day names missing from the chart	Normalize the Day_of_Week column using .str.strip().str.title() before grouping.
7. Key Takeaways

Through this AI Coding module, I learned:

Tokenization: How GPT-2 converts text into numerical token IDs.
AI API Integration: How to connect Python applications with large language models using the Groq API.
API Security: How to securely manage API keys using Google Colab Secrets.
Debugging: How to identify and fix real-world bugs in an AI-powered application.
Data Cleaning: Why normalizing text data is important for accurate data analysis and visualization.

Conclusion: This project helped me understand the practical use of Generative AI in Python programming, API integration, tokenization, and real-world debugging.
