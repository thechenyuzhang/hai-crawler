# What do journaling prompts ask people to do?

“Describe a moment you handled differently this week” asks for a specific memory. “What will you try tomorrow?” asks for a plan. Both could appear on a page about reflection, yet they invite different kinds of thinking. These invented prompts illustrate why this project looks at verbs and time horizons as well as topics.

## Why collect the surrounding context?

I built this pipeline as a research assistant at Stanford HAI when asked to collect journaling prompts. A manual list could have answered the immediate request, but it would have made it difficult to revisit the source of a particular question or explain why one kind of reflection dominated. Keeping the prompt and its source together made those follow-up questions possible.

## From pages to an analysis corpus

The [extractor](firecrawl_prompt_extractor.py) collects candidate prompts. [Metadata enrichment](extract_meta_data.py) connects rows to their source. The [analysis code](data_analysis.py) explores recurring patterns. A reader can inspect the saved tables without repeating collection or requesting model annotations.

| Snapshot | Prompt rows | Distinct nonempty source URL strings |
|---|---:|---:|
| Enriched | 64,215 | 2,081 |
| Filtered | 54,251 | 1,830 |
| Difference | 9,964 | 251 |

The filtered file contains about 84.5% as many rows as the enriched file. These totals describe the two snapshots. Explaining each exclusion requires a row-level comparison with the filtering rules.

## How to interpret a cluster

The [archived cluster shares](analysis_outputs/cluster_shares.txt) report ten groups. The largest, labeled “Self-Reflection and Individuality,” accounts for 52.8% in that run. The next largest, “Personal Identity and Purpose,” accounts for 12.4%. The similarity of those names is a good reason to read examples from each group before assigning a psychological meaning to their separation. The [analysis report](analysis_outputs/final_output.txt) gives context for the groups. A cluster number is meaningful only within the run that produced it.

![Two-dimensional view of the archived prompt collection](analysis_outputs/tsne_visualization.png)

A dense part of the plot can reflect similar wording from a prolific site. A URL can also represent a mirror, a repeated template or another page by the same author. Counting each prompt equally gives more weight to sites that supply long lists.

## Reproduce the file counts

```sh
python3 count_corpus.py
```

The [counter](count_corpus.py) uses the CSV parser so quoted line breaks stay inside a row. It trims surrounding spaces in the source field and counts distinct nonempty strings. It sends no text to external services.

A useful follow-up would compare the observed distribution with one that gives each source domain equal weight, then inspect near-duplicate prompts across domains. That would help separate widely shared themes from the editorial preferences of a few sites. The archive describes available prompts, with no evidence about how often people use them or whether they help.

[Curation notes (archive)](https://github.com/thechenyuzhang/hai-crawler/blob/a35d972673249f59b5f2270e97d956637defe398/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
