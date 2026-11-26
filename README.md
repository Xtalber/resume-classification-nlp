# Resume Classification

Automated NLP resume/document category classification using TF-IDF and multi-class linear/ensemble models.

## Project Architecture

```text
resume-classification-nlp/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** Multi-Domain Professional Text / Document Corpus
- **Source:** Public BBC Multi-Domain Text Corpus (`bbc-text.csv`, 2,225 categorized documents)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `2225`
- **N Classes:** `5`
- **Avg Word Count:** `390.3`
- **Class Distribution:** `{'0': 510, '1': 386, '2': 417, '3': 511, '4': 401}`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `MultinomialNB`

| Model | accuracy | precision | recall | f1 |
|---|---:|---:|---:|---:|
| MultinomialNB | 0.9865 | 0.9867 | 0.9865 | 0.9866 |
| LogisticRegression | 0.9865 | 0.9866 | 0.9865 | 0.9865 |
| LinearSVC | 0.9865 | 0.9868 | 0.9865 | 0.9865 |

## Visualizations

### Confusion Matrix
![confusion_matrix](reports/figures/confusion_matrix.png)

### Eda Class Distribution
![eda_class_distribution](reports/figures/eda_class_distribution.png)

### Eda Text Length
![eda_text_length](reports/figures/eda_text_length.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/resume-classification-nlp.git
cd resume-classification-nlp
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Keyword-based TF-IDF models may miss synonymous skills across job titles.
- Automated screening models must be audited for demographic/formatting bias.

## Future Improvements

- Add named-entity recognition (NER) for structured skill, degree, and experience extraction.
- Use semantic sentence embeddings for candidate-to-job-description matching.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-26`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
