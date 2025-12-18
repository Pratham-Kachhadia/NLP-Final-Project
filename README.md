# Grammar Error Detection

A machine learning project that detects grammatical errors using two approaches:
1. **LLM-based detection** using OpenAI's GPT models
2. **Probabilistic parser-based detection** using constituency parsing

## Prerequisites

- Python 3.10 or higher
- Git
- OpenAI API key (for LLM-based detection)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd grammar-error-detection
```

### 2. Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
.\venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Download spaCy Model

The project uses spaCy's English model for NLP processing:

```bash
python -m spacy download en_core_web_sm
```

### 5. Download Benepar Model

Benepar (Berkeley Neural Parser) is used for constituency parsing:

```python
python -c "import benepar; benepar.download('benepar_en3')"
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```bash
# Windows PowerShell
"OPENAI_API_KEY=your_openai_api_key_here" | Out-File -FilePath .env -Encoding utf8

# macOS/Linux
echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
```

Replace `your_openai_api_key_here` with your actual OpenAI API key from https://platform.openai.com/api-keys

## Project Structure

```
grammar-error-detection/
├── data/                      # Dataset files
│   ├── bea19.m2              # BEA 2019 dataset
│   ├── conll14.m2            # CoNLL-2014 dataset
│   ├── bea19_processed.csv   # Processed BEA data
│   ├── conll14_processed.csv # Processed CoNLL data
│   └── llm_eval_subset.csv   # Subset for LLM evaluation
├── llm/                       # LLM-based detection
│   ├── llm_model.py          # LLM model wrapper
│   ├── llm_prompting.py      # Prompt templates
│   └── llm_inference.py      # LLM inference script
├── parser/                    # Parser-based detection
│   ├── parser_model.py       # Probabilistic parser model
│   ├── parser_features.py    # Feature extraction
│   └── parser_inference.py   # Parser inference script
├── evaluation/                # Evaluation metrics
│   ├── metrics.py            # Performance metrics
│   ├── evaluate_llm.py       # Evaluate LLM results
│   ├── evaluate_parser.py    # Evaluate parser results
│   └── error_analysis.py     # Error analysis tools
├── scripts/                   # Preprocessing scripts
│   ├── preprocess_bea.py     # Process BEA dataset
│   ├── preprocess_conll.py   # Process CoNLL dataset
│   └── sample_llm_data.py    # Sample data for LLM eval
├── results/                   # Output results
├── requirements.txt          # Python dependencies
└── .env                      # Environment variables (create this)
```

## Usage

### Data Preprocessing

Before running inference, preprocess the datasets:

```bash
# Process CoNLL-2014 dataset
python scripts/preprocess_conll.py

# Process BEA-2019 dataset
python scripts/preprocess_bea.py

# Create a sample subset for LLM evaluation
python scripts/sample_llm_data.py
```

### Running LLM-based Detection

```bash
python llm/llm_inference.py
```

This will:
- Load sentences from `data/llm_eval_subset.csv`
- Use OpenAI's GPT model to detect grammar errors
- Save results to `results/llm_results.csv`

### Running Parser-based Detection

```bash
python parser/parser_inference.py
```

This will:
- Load sentences from `data/conll14_processed.csv`
- Use constituency parsing to detect errors
- Save results to `results/parser_results.csv`

### Evaluating Results

Evaluate LLM performance:
```bash
python evaluation/evaluate_llm.py
```

Evaluate parser performance:
```bash
python evaluation/evaluate_parser.py
```

Perform error analysis:
```bash
python evaluation/error_analysis.py
```

## Dependencies

- **openai**: OpenAI API client for GPT models
- **spacy**: Natural language processing library
- **benepar**: Berkeley Neural Parser for constituency parsing
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning metrics
- **tqdm**: Progress bars
- **matplotlib**: Plotting and visualization
- **python-dotenv**: Environment variable management

## Troubleshooting

### Issue: ModuleNotFoundError

Make sure your virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: spaCy model not found

Download the English model:
```bash
python -m spacy download en_core_web_sm
```

### Issue: Benepar model not found

Download the parser model:
```python
python -c "import benepar; benepar.download('benepar_en3')"
```

### Issue: OpenAI API errors

- Verify your API key is correct in the `.env` file
- Check your OpenAI account has credits available
- Ensure you have internet connectivity

### Issue: Data files not found

Run the preprocessing scripts first:
```bash
python scripts/preprocess_conll.py
python scripts/preprocess_bea.py
```

## Notes

- The LLM-based approach requires an active internet connection and OpenAI API credits
- Processing large datasets with the LLM may take time and incur API costs
- The parser-based approach runs locally and doesn't require API access
- Make sure to have the original `.m2` dataset files in the `data/` directory before preprocessing

## License

[Add your license information here]

## Contributors

[Add contributor information here]
