# Prompt 03: Zero shot vs Few shot 

**Task: ** Classification - Query, complaint and feedback 

## Zero shot (before)
```
classify as complaint, query or a feedback
"My order has arrived safely, thanks!"

```

## Few shot (after)
```
classify as complaint, query or a feedback
"Where is my invoice"-> query
"Great service, thanks!"-> feedback
"Item arrived broken"-> complaint
uers-message-to-classify-:"My order has arrived safely, thanks!"


## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| Gemini | before | 5|5  |5|5  |
| Gemini | after | 5 |5  |5| 5 |
| Copilot | before |5  |4 | 4 |5|
| Copilot | after |5  |4  |4  |5  |

## Failure observed
some changes in explaintation
## Change made
made changes in prompt and got the want solution
## Result after change
Improved 
## Honest conclusion
after changing the prompt also in some applications, but it is not giving any solutions which we wanted  
