
# 2 - AI Coding

**Author:** Lathish Varma  
**Course:** Generative AI Module, SIST Phase 3 Technical Training

This folder demonstrates how I use AI for coding, calling AI models using Python, understanding tokenization, and fixing real-world bugs.

## 1. Folder Contents

| File | Type | Description |
|---|---|---|
| GenAI_foundations (1).ipynb | Notebook | GPT-2 tokenizer demonstration |
| Groq_bot.ipynb | Notebook | Groq API chatbot using Python |
| bug-fix.md | Documentation | Details of two bugs and their solutions |
| bug_demo.py | Python Script | Demonstrates bugs before and after fixes |
| README.md | Documentation | Project guide |

---

## 2. GenAI Foundations (Tokenizer)

**Goal:** Understand how language models convert text into numerical tokens.

**Library:** transformers

```python
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("gpt2")

text = "Generative AI is Amazing"

ids = tok.encode(text)

print(ids)
```

**What I learned:**
- Text is converted into token IDs.
- Language models process numerical tokens.
- Tokenization is an important part of Generative AI.

---

## 3. Groq Chatbot (API Call)

**Goal:** Connect a large language model to Python using the Groq API.

**Libraries:** groq, google.colab

**Model:** openai/gpt-oss-120b

### How it works

1. Read the API key from Google Colab Secrets.
2. Install the Groq library.
3. Import the Groq client.
4. Create a client using the API key.
5. Send a question to the AI model.
6. Display the generated response.

**Question:** Explain the importance of fast language models.

**Result:** The model generated an explanation about speed, user experience, and computational cost.

**What I learned:**
- How to call AI models using Python.
- How API requests and responses work.
- How to protect API keys using Colab Secrets.

---

## 4. Bugs Found and Fixed

**Project:** 4-mini-project (Social Media Engagement Studio)

### Bug 1: Markdown-Fenced JSON

**Problem:** The AI model sometimes returns JSON inside Markdown code fences. Direct use of `json.loads()` causes a parsing error.

**Fix:** Implemented `parse_ideas_json()` in `app.py` to remove Markdown fences and extract the JSON object before parsing.

### Bug 2: Unnormalized Day_of_Week

**Problem:** Day names containing lowercase letters or extra spaces, such as `" monday "`, are not matched correctly.

**Fix:**

```python
df["Day_of_Week"] = (
    df["Day_of_Week"].str.strip().str.title()
)
```

This normalizes day names before grouping and chart generation.

**Testing:**

```bash
python bug_demo.py
```

Full details: [bug-fix.md](bug-fix.md)

---

## 5. How to Run

### Google Colab Notebooks

1. Open Google Colab.
2. Upload the `.ipynb` files.
3. For Groq, add `GROQ_API_KEY` under Colab Secrets.
4. Enable notebook access.
5. Run all cells from top to bottom.

Install missing libraries if required:

```python
!pip install groq transformers
```

### Run Bug Demo

Open your terminal:

```bash
cd my-ai-portfolio-template/2-ai-coding

pip install pandas

python bug_demo.py
```

---

## 6. Troubleshooting

| Problem | Solution |
|---|---|
| GROQ_API_KEY not found | Add the key to Colab Secrets |
| groq module missing | pip install groq |
| transformers module missing | pip install transformers |
| pandas module missing | pip install pandas |
| JSON parsing error | Use parse_ideas_json() |
| Day names missing | Normalize Day_of_Week |

---

## 7. Key Takeaways

1. Learned how tokenization works.
2. Integrated AI models into Python using the Groq API.
3. Learned secure API key management.
4. Identified and fixed real-world bugs.
5. Improved data cleaning and debugging skills.

**Conclusion:** This project helped me gain practical experience in Generative AI, Python API integration, tokenization, and real-world debugging.
