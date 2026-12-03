# Prompt 02: prompt_constraint,tone

**Task: ** summarize the text 

## Weak prompt (before)
```
Summarize the text below -<content in football History: source- Wikipedia>
```

## Improved prompt (after)
```
summarize the text below

CONSTRAINTS:
-Maximum 50 words
-Exactly 3 bullet points  
- I don't want any technical jargons
- do not add any facts or citations that are not in the text
TONE: FORMAL manner
TEXT:Football is a family of team sports in which the object is to get the ball over a goal line, into a goal, or between goalposts using merely the body (by carrying, throwing, or kicking).[1][2][3]
Unqualified, the word football generally means the form of football that is the most popular where the word is used. Sports commonly called football include association football (known as soccer in Australia, Canada, South Africa, the United States, and sometimes in Ireland and New Zealand); Australian rules football; Gaelic football; gridiron football (specifically American football, arena football, or Canadian football); International rules football; rugby league football; and rugby union football.[4] These various forms of football share, to varying degrees, common origins and are known as "football codes".
There are a number of references to traditional, ancient, or prehistoric ball games played in many different parts of the world.[5][6][7] Contemporary codes of football can be traced back to the codification of these games at English public schools during the 19th century, itself an outgrowth of medieval football.[8][9] The expansion and cultural power of the British Empire allowed these rules of football to spread to areas of British influence outside the directly controlled empire.[10] By the end of the 19th century, distinct regional codes were already developing: Gaelic football, for example, deliberately incorporated the rules of local traditional football games to maintain their heritage.[11] The FA allowed professionalism in English association football in 1885. Three years later twelve English clubs got together and set up the Football League, which introduced a regular league competition that gave professional clubs scheduled fixtures. During the 20th century, several of the various kinds of football grew to become some of the most popular team sports in the world.[12]
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| Gemini | before | 5 |4  |4|5  |
| Gemini | after | 5 |5  |4| 5 |
| Copilot | before |5  |4 | 3 |5|
| Copilot | after |5  |4  |4  |5  |

## Failure observed
it giving the answer as like, asked in previous prompt 
## Change made
made changes in prompt and got the want solution
## Result after change
Improved 
## Honest conclusion
after changing the prompt also in some applications, but it is not giving any solutions which we wanted  
