# Prompt 01:  Debugging with Context

**Task:**Get the AI to find and fix a Python error.

## Weak prompt (before)
Fix this code

for i in range(5)
    print(i)

## Improved prompt (after)
```
ROLE: You are a Python tutor.
TASK: Find and fix the error in my code, and explain why it happened.
CODE:
for i in range(5)
    print(i)
ERROR: SyntaxError: expected ':'
EXPECTED OUTPUT: Numbers 0 to 4, one per line.
INSTRUCTIONS / CONSTRAINTS: Show the corrected code first, then explain in 2 sentences for a beginner.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before |5|5|4|5|
| ChatGPT | after | 5 |5  | 4 |5  |
| Gemini | before | 5 |5  |5 |5  |
| Gemini | after | 5 |5  |3  | 5 |
| Claude | before |5  |5  |2  |5  |
| Claude | after | 5 | 4 | 3 | 5 |
| Copilot | before |5  |5  | 5 |5|
| Copilot | after |5  |4  |4  |5  |

## Failure observed
i have not observed  any failure in given prompt 
## Change made
made changes in prompt and got the want
## Result after change
Improved 
|Tool|Before Average|After Average|
|------|------------|-------------|
|ChatGPT|4.50/5|5.00/5|
|Gemini|4.00/5|4.75/5|
|Claude|4.50/5|5.00/5|
|Copilot|4.00/5|5.00/5|
## Honest conclusion
after changing the prompt also in some applications, but it is not giving any solutions which we wanted 
