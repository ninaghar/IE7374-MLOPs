# Lab 6: Financial Sentiment Classification Using Few-Shot Learning

## Project Overview

This project implements a financial sentiment classifier using few-shot prompting with **Gemma 4 12B**, running locally through **Ollama**.

The project is based on the original Few-Shot Learning lab, which classified restaurant reviews. I modified the implementation to classify financial news sentences into three sentiment categories: positive, negative, and neutral.

The project also compares zero-shot and few-shot prompting to evaluate whether providing labeled examples improves classification accuracy.

## Dataset

- **Dataset:** Financial PhraseBank
- **Source:** Hugging Face
- **Categories:** Positive, Negative, Neutral
- **Few-shot examples:** 9 sentences (3 per category)
- **Test dataset:** 30 sentences (10 per category)

The dataset contains financial sentences labeled according to their sentiment. The selected test sentences are separate from the few-shot examples.

## Model and Technologies

- **Model:** Gemma 4 12B (`gemma4:12b`)
- **Model Runner:** Ollama
- **Language:** Python
- **Libraries:** pandas, datasets, scikit-learn, matplotlib, seaborn, ollama
- **Environment:** Jupyter Notebook

Ollama allows the language model to run locally without requiring an OpenAI API key or paid API credits.

## Modifications to the Original Lab

The following changes were made to the original Few-Shot Learning notebook:

1. **Different dataset:** Replaced restaurant reviews with the Financial PhraseBank dataset.
2. **Different classification task:** Changed the categories to positive, negative, and neutral financial sentiment.
3. **Different model:** Replaced the cloud-based OpenAI model with Gemma 4 12B running locally through Ollama.
4. **Few-shot prompting:** Provided nine labeled financial examples to guide model predictions.
5. **Zero-shot comparison:** Added a zero-shot classifier to compare predictions with few-shot prompting.
6. **Model evaluation:** Added accuracy, precision, recall, and F1-score.
7. **Visualizations:** Added an accuracy comparison chart and a confusion matrix.
8. **Error analysis:** Added a section to examine incorrectly classified financial sentences.

## Project Structure

```text
lab6_financial_sentiment/
├── financial_sentiment_few_shot.ipynb
├── requirements.txt
├── README.md
├── .gitignore
├── few_shot_examples.csv
├── test_sentences.csv
└── results/
    ├── predictions.csv
    ├── accuracy_comparison.png
    └── confusion_matrix.png
```

The `results/` files are generated after running the evaluation.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd lab6_financial_sentiment
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Python dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 4. Install and configure Ollama

Download Ollama from https://ollama.com/download.

Once Ollama is installed, download the Gemma model:

```bash
ollama pull gemma4:12b
```

Verify that the model is available:

```bash
ollama list
```

Make sure Ollama is running before executing the notebook.

### 5. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `financial_sentiment_few_shot.ipynb` and execute the cells in order.

## Methodology

### Zero-Shot Classification

The model is given instructions to classify financial sentences without receiving labeled examples.

### Few-Shot Classification

The model receives nine labeled financial sentences (three positive, three negative, and three neutral) before classifying a new sentence.

### Evaluation

Both methods classify the same 30 test sentences.

Their predictions are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

The experiment investigates whether few-shot prompting improves financial sentiment classification compared with zero-shot prompting.

## Results

| Classification Method | Accuracy |
|---|---|
| Zero-Shot | To be added |
| Few-Shot | To be added |

### Visualizations

**Accuracy Comparison**

`results/accuracy_comparison.png`

**Few-Shot Confusion Matrix**

`results/confusion_matrix.png`

## Conclusion

The project demonstrates how a locally running large language model can perform financial sentiment classification using zero-shot and few-shot prompting.

The results section will compare the two approaches and discuss whether providing labeled examples improves accuracy.

The project also demonstrates that language models can be used for classification without updating model weights or relying on paid cloud APIs.

## References

- Financial PhraseBank: https://huggingface.co/datasets/takala/financial_phrasebank
- Ollama: https://ollama.com
- Gemma Models: https://ollama.com/library
- Original Few-Shot Learning lab notebook
