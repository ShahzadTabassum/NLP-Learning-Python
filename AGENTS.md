# AGENTS.md

## Architecture

This is a Python-based NLP learning project with simple scripts and Jupyter notebooks for experimenting with natural language processing techniques.

- **Key Files**: `main.py` (standalone script), `NLP GPT.ipynb` (Jupyter notebook)
- **Current Focus**: Basic text tokenization using NLTK
- **Data Flow**: Input text → tokenization → output tokens

## Developer Workflows

- **Running Scripts**: Use `python main.py` to execute tokenization example
- **Notebook Development**: Open `NLP GPT.ipynb` in Jupyter for interactive NLP experiments
- **Environment**: Activate virtual environment with `.venv` before running Python code
- **Dependencies**: Install NLTK via `pip install nltk`; corpora downloaded automatically on first run

## Patterns and Conventions

- **Tokenization**: Use `nltk.tokenize.word_tokenize()` for splitting text into words, as seen in `main.py` lines 5-10
- **Corpora Downloads**: Call `nltk.download()` for required resources like 'punkt' and 'stopwords' at script/notebook start
- **Text Examples**: Hardcoded sample texts like "I love digital marketing! It is amazing." for testing
- **Output**: Print tokenized results directly to console

## Integration Points

- **NLTK Library**: Primary NLP toolkit; no external APIs integrated yet
- **Future Extensions**: Project named suggests GPT integration; follow pattern of importing and using libraries like OpenAI API in new cells/scripts
