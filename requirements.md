# Requirements

## Python

- **Python 3.13** (the version in the `myenv1` virtual environment)

## Python packages

| Package     | Version tested | Used for                                             |
|-------------|----------------|------------------------------------------------------|
| `nltk`      | 3.10.4         | Tokenization, stemming, lemmatization (`machine-learning/`) |
| `ipykernel` | 7.4.0          | Running the `.ipynb` notebooks in VS Code / Jupyter  |
| `pandas`    | 3.1.2          | Loading datasets (`15-Bag+Of+Words`)                 |
| `scikit-learn` | 1.9.1       | `CountVectorizer` for Bag of Words / n-grams         |
| `numpy`     | 2.5.5          | Arrays and print options                             |
| `tensorflow` | 2.22.0 (needs ~2 GB disk) | Keras neural networks (`deep-learning/ann_pipeline_demo.py`) |
| `tensorboard` | 2.22.0         | Training logs via the Keras `TensorBoard` callback (not installed automatically with TensorFlow 2.22) |

All other imports (`os`, `csv`, `abc`, …) come from the Python standard library.

## NLTK data

NLTK's models are downloaded separately from the package. Run this once (and again if you see a `LookupError`):

```python
import nltk
nltk.download('punkt_tab')   # sent_tokenize, word_tokenize (NLTK >= 3.8.2)
nltk.download('punkt')       # same, for older NLTK versions
nltk.download('wordnet')     # WordNetLemmatizer
nltk.download('averaged_perceptron_tagger_eng')  # pos_tag
nltk.download('maxent_ne_chunker_tab')           # ne_chunk
nltk.download('words')                           # ne_chunk
nltk.download('stopwords')                       # stopword removal
```

The data is saved to `C:\Users\<you>\AppData\Roaming\nltk_data` by default.

| Notebook | NLTK data needed |
|----------|------------------|
| `4-Tokenization+Example+Using+NLTK.ipynb` | `punkt_tab` |
| `5-Stemming+And+Its+Types-+Text+Preprocessing.ipynb` | none (Porter, Regexp and Snowball stemmers are rule-based) |
| `6-Lemmatization-+Text+Preprocessing.ipynb` | `wordnet` |
| `9-Named+Entity+Recognition.ipynb` | `punkt_tab`, `averaged_perceptron_tagger_eng`, `maxent_ne_chunker_tab`, `words` |
| `15-Bag+Of+Words+Practical's.ipynb` | `stopwords` |
| `16-TF-IDF+Practical.ipynb` | `stopwords`, `wordnet` |

## Datasets

`15-Bag+Of+Words+Practical's.ipynb` reads `machine-learning/smsspamcollection/SMSSpamCollection`, the
[SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) from the UCI Machine Learning Repository
(5,572 SMS messages labelled `ham` or `spam`).

## Setup

```powershell
# create and activate the virtual environment
python -m venv myenv1
myenv1\Scripts\activate

# install packages
pip install -r requirements.txt

# download NLTK data
python -c "import nltk; [nltk.download(p) for p in ('punkt_tab', 'punkt', 'wordnet', 'averaged_perceptron_tagger_eng', 'maxent_ne_chunker_tab', 'words', 'stopwords')]"
```

In VS Code, select **myenv1** as the notebook kernel (top-right of the notebook).
