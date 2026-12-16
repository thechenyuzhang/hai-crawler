# What do journaling prompts ask people to do?

This project turns web pages into a corpus of reflection prompts and examines recurring topics, verbs and time horizons. Source provenance and filtering affect the interpretation of every chart.

## Follow the analysis

Follow [prompt extraction](firecrawl_prompt_extractor.py), [metadata enrichment](extract_meta_data.py) and [corpus analysis](data_analysis.py). Read the [analysis report](analysis_outputs/final_output.txt) beside [the cluster shares](analysis_outputs/cluster_shares.txt).

The raw enriched table contains 64,215 rows from 2,081 distinct URL strings. The filtered version contains 54,251 rows from 1,830 URL strings. URL counts do not measure independent authors. The archived report’s ten clusters describe its particular analysis run.

## Offline check

```sh
python3 count_corpus.py
```

## Results and limits

The counter uses a CSV reader to preserve quoted line breaks. It reads both local exports without crawling, embedding or sending prompts to a provider.

[Curation notes at the original revision](https://github.com/thechenyuzhang/hai-crawler/blob/a35d972673249f59b5f2270e97d956637defe398/README.md)
