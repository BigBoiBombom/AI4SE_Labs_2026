# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: I appreciate the inclusion of CoT (a bit different from section-defining frameworks); look up think tags for CoT alternatives

## Task 2
- Awarded: 1b
- Commentary: visualisation in Task 4; your CoT best accuraccy is not surprising, but CoT having the best time is rather unusual - you make some remarks about this, but would be interesting to find out more (Claude was the model, right?); look up think tags as an alternative way to prompt LLM to reason

## Task 3
- Awarded: 1b
- Commentary: classification/retrieval metrics are good choice here; nice that you used several of them

## Task 4
- Awarded: 2b
- Commentary: I like the multitude of diagrams; I appreciate the boxplot - I usually recommend expanding it to violin plot for extra info, but with this distribution, it might actually end up being less informative; I particularly appreciate accuracy vs. elapsed time; in future, consider testing data normality to see whether you can apply parametric tests before applying non-parametric ones right away

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: JSON as only output is a bit more structured than originally expected, but of course it meets the assignment, and is great for further automatized processing; extra fields like category, review findings, history, and status are great; explicit instruction of treating inputs as data is nice; stemming and semantic similarity is great deterministic addition (have you considered e.g. lemmatization as alternative?); good that you used iteration cap; the way similarity is used enables easy traceability but getting an item approved is very difficult - maybe more loose threshold (than 0.84) would be an improvement? but perhaps you tested it and it did not work well; ALLOWED_MODELS is not used, it seems
- Breakdown:

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

# Week 05 Designing
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: nice inquiries, e.g. about scalability; interesting that you were the one to make the decision - most people delegated this to LLM; LLM is supposed to be your tool, and you nicely set boundaries by not delegating decisions that you want to be the one to make

## Task 2
- Awarded: 1b
- Commentary: nice that you re-iterate upon the ADR; I really like the table with different aspects scored, althought some commentary to each row would probably be required by your superiors if you handed them this ADR (well, depends on the concrete people, of course); I miss explicit reasoning why you chose the option you chose - there pros/cons, consequences, details of implementation, but not the reasoning

## Task 3
- Awarded: 2b
- Commentary: nice that you observed speed/quality increase with the skill; you could mitigate the shortcomings by refining the skill - you can even request it to discuss ideas/questions with you, skill does not have to necessarily bring autonomy, but it should definitely ease the pressure of writing prompts; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on