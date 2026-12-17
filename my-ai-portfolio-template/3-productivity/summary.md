# Summary Sample: How Tokenization Works

**Source:** my notebook `my-ai-portfolio-template/2-ai-coding/Genai_Foundations.ipynb`

**Prompt used:**
> Summarize in 4 bullet points, under 80 words, how a tokenizer turns text into numbers for a language model. Beginner level. Use only facts about tokenization, no extra claims.

## AI Summary
- A tokenizer breaks input text into smaller units called **tokens**, which can be whole words, subwords, or characters.
- Each token maps to a numeric **token ID** in the model's vocabulary so the model can process it mathematically.
- Tokenization determines how many tokens a prompt and response use, which affects context window limits and API usage.
- Different models or tokenizers can split the same text into different token counts and IDs.

## My Review
| Check | Result |
|-------|--------|
| 4 bullet points | Yes |
| Under 80 words | Yes, 65 words |
| Matches notebook topic | Yes, based on `Genai_Foundations.ipynb` |
| Only tokenization facts | Yes, no extra claims |

**Example code pattern:**
```python
# Run your exact tokenizer snippet from Genai_Foundations.ipynb here
# and record the printed token IDs from your notebook output.
