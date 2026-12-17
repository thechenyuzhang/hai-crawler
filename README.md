# Whose idea of reflection appears in a journaling dataset?

**CSSSA 2025 · Poster track**

Chenyu Zhang and Xingyu Li · *Building Research-Ready Textual Datasets at Scale: An LLM Case Study on Mindfulness Prompts*

At Stanford HAI, I was asked to collect journaling prompts. As a research assistant, I built a pipeline to extract them from web pages and preserve each prompt's source. The decision to keep that extra field changed what I could ask about the collection.

**Ten hostnames account for 9,648 of the 54,251 filtered rows, or 17.8%.** A collection can contain tens of thousands of prompts and still give a small number of publishers considerable influence over which themes appear common.

## What counts as one source?

Consider two invented prompts. “Describe a moment you handled differently this week” asks for a memory. “What will you try tomorrow?” asks for a plan. A single site could publish hundreds of variations on the first question and shift the apparent balance between recollection and planning.

| Saved table | Prompt rows | Distinct source URLs | Distinct hostnames |
|---|---:|---:|---:|
| Enriched | 64,215 | 2,081 | 1,223 |
| Filtered | 54,251 | 1,830 | 1,087 |

The filtered table contains 9,964 fewer rows and 251 fewer URL strings. Explaining each difference requires matching records across the two files. A hostname can host many authors, and one publisher can use several hostnames.

[Candidate extraction](firecrawl_prompt_extractor.py) → [Source enrichment](extract_meta_data.py) → [Exploratory analysis](data_analysis.py)

## How to interpret a cluster

The [archived cluster shares](analysis_outputs/cluster_shares.txt) report ten groups. The largest, labeled “Self-Reflection and Individuality,” accounts for 52.8% in that run. The next largest, “Personal Identity and Purpose,” accounts for 12.4%. The similarity of those names is a good reason to read examples from each group before assigning a psychological meaning to their separation. The [analysis report](analysis_outputs/final_output.txt) gives context for the groups. A cluster number is meaningful only within the run that produced it.

![Two-dimensional view of the archived prompt collection](analysis_outputs/tsne_visualization.png)

I would repeat the summary with equal weight per hostname and compare the ranking of themes. If it changes, I would inspect near-duplicates within and across sites. The collection describes prompts available online. How often people use them and whether they help are separate research questions.

<details>
<summary>Reproduce the source counts without collecting new data</summary>

```sh
python3 count_corpus.py
```

The [counter](count_corpus.py) uses the CSV parser so quoted line breaks stay inside a row. It trims surrounding spaces in the source field and counts distinct nonempty strings. It sends no text to external services.

The following extension uses the parsed hostname, retaining distinct subdomains. It prints only aggregate counts.

```sh
python3 - <<'PY'
import csv
from collections import Counter
from urllib.parse import urlsplit

for name in ("enriched_prompts.csv", "filtered_enriched_prompts.csv"):
    with open(name, encoding="utf-8-sig", newline="") as stream:
        hosts = Counter(urlsplit(row["source url"].strip()).hostname
                        for row in csv.DictReader(stream) if row["source url"].strip())
    print(name, len(hosts), sum(count for _, count in hosts.most_common(10)))
PY
```

</details>

[Curation notes (archive)](https://github.com/thechenyuzhang/hai-crawler/blob/a35d972673249f59b5f2270e97d956637defe398/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
