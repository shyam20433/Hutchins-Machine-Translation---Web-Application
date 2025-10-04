# Hutchins Machine Translation - Web Application

A **Flask-based web interface** for the Hutchins Machine Translation system, featuring real-time visualization of all three translation stages and support for multiple target languages.

---

## 🌟 Features

- **3-Stage Translation Pipeline**: Visualize Analysis → Transfer → Generation
- **Multi-Language Support**: Translate English to Spanish, French, or German
- **Real-time Processing**: Instant translation with detailed stage breakdowns
- **Educational Focus**: See linguistic transformations at each step
- **Modern UI**: Clean, responsive interface with tabular data visualization

---

## 📊 System Architecture

### Application Flow

```mermaid
flowchart TD
    Start([User enters text]) --> Form[Web Form]
    Form --> Select[Select Target Language]
    Select --> Submit[Submit Request]
    Submit --> Flask[Flask Backend]
    
    Flask --> Create[Create Translator Instance]
    Create --> Stage1[Stage 1: Analysis]
    
    Stage1 --> Spacy[spaCy NLP Processing]
    Spacy --> Tokens[Token + POS + Dependency]
    Tokens --> Stage2[Stage 2: Transfer]
    
    Stage2 --> Rules[Apply Grammar Rules]
    Rules --> Reorder{Language-specific<br/>reordering?}
    Reorder -->|Spanish/French| SwapOrder[NOUN-ADJ]
    Reorder -->|German| KeepOrder[ADJ-NOUN]
    
    SwapOrder --> Stage3[Stage 3: Generation]
    KeepOrder --> Stage3
    
    Stage3 --> Lookup[Lexicon Lookup]
    Lookup --> Surface[Surface Realization]
    Surface --> Render[Render HTML Template]
    Render --> Display([Display Results])
    
    style Stage1 fill:#e1f5ff
    style Stage2 fill:#fff4e1
    style Stage3 fill:#e8f5e9
    style Flask fill:#f3e5f5
```

### Multi-Language Translation Flow

```mermaid
graph LR
    subgraph Input
        A[English Text:<br/>'the big house']
    end
    
    subgraph Stage1[Stage 1: Analysis]
        B[spaCy Processing]
        C[DET + ADJ + NOUN]
    end
    
    subgraph Stage2[Stage 2: Transfer]
        D{Target Language?}
        E[Spanish/French:<br/>Reorder to NOUN-ADJ]
        F[German:<br/>Keep ADJ-NOUN]
    end
    
    subgraph Stage3[Stage 3: Generation]
        G[Lexicon Lookup]
    end
    
    subgraph Output
        H[Spanish: 'El casa grande']
        I[French: 'Le maison grand']
        J[German: 'Das groß Haus']
    end
    
    A --> B --> C --> D
    D -->|es/fr| E --> G
    D -->|de| F --> G
    G --> H
    G --> I
    G --> J
    
    style Stage1 fill:#e1f5ff
    style Stage2 fill:#fff4e1
    style Stage3 fill:#e8f5e9
```

### Component Architecture

```mermaid
classDiagram
    class FlaskApp {
        +SUPPORTED_LANGUAGES: dict
        +index() route
        +generate_translation_steps()
    }
    
    class DynamicHutchinsTranslator {
        +source_lang: str
        +target_lang: str
        +lexicon: dict
        +grammar_rules: list
        +nlp_source: spaCy
        +analyze_with_spacy()
        +apply_grammar_rules()
        +translate_word()
    }
    
    class Lexicon {
        <<Multi-Language>>
        +en-to-es: dict
        +en-to-fr: dict
        +en-to-de: dict
    }
    
    class GrammarRules {
        +adj_noun_reorder
        +adj_noun_no_reorder
    }
    
    class HTMLTemplate {
        +Stage 1 Table
        +Stage 2 Table
        +Stage 3 Table
        +Language Selector
    }
    
    FlaskApp --> DynamicHutchinsTranslator
    DynamicHutchinsTranslator --> Lexicon
    DynamicHutchinsTranslator --> GrammarRules
    FlaskApp --> HTMLTemplate
```

### Request-Response Sequence

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Flask
    participant Translator
    participant spaCy
    participant Lexicon
    
    User->>Browser: Enter text & select language
    Browser->>Flask: POST /
    Flask->>Translator: Create instance(en, target_lang)
    
    Note over Translator: Stage 1: Analysis
    Translator->>spaCy: analyze_with_spacy(text)
    spaCy-->>Translator: [(token, pos, dep), ...]
    
    Note over Translator: Stage 2: Transfer
    Translator->>Translator: apply_grammar_rules()
    Translator-->>Translator: Reordered structure
    
    Note over Translator: Stage 3: Generation
    loop For each token
        Translator->>Lexicon: translate_word(word, target_lang)
        Lexicon-->>Translator: translated_word
    end
    
    Translator-->>Flask: {analysis, transferred, generation, final}
    Flask->>Browser: Render HTML with results
    Browser->>User: Display 3 stages + final translation
```

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+
- pip package manager

### Step 1: Clone/Download Project

```bash
cd c:\Users\shyam\CascadeProjects\windsurf-project
```

### Step 2: Create Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Download spaCy Model

```powershell
python -m spacy download en_core_web_sm
```

### Step 5: Run the Flask App

```powershell
python app.py
```

The server will start on **http://127.0.0.1:89898**

---

## 💻 Usage

### Web Interface

1. **Open browser** to `http://127.0.0.1:89898`
2. **Enter English text** (e.g., "the big house")
3. **Select target language** from dropdown:
   - Spanish (es)
   - French (fr)
   - German (de)
4. **Click "Translate"**
5. **View results** in 3 stages:

#### Stage 1: Analysis
- See tokenization, POS tags, and dependency parsing
- Powered by spaCy NLP engine

#### Stage 2: Transfer
- View grammatical transformations
- Spanish/French: ADJ-NOUN → NOUN-ADJ
- German: ADJ-NOUN (no reordering)

#### Stage 3: Generation
- Word-by-word lexical translation
- Final surface form with capitalization

---

## 🌍 Supported Language Pairs

| Source | Target | Grammar Rule | Example |
|--------|--------|--------------|---------|
| English | Spanish (es) | ADJ-NOUN → NOUN-ADJ | "big house" → "casa grande" |
| English | French (fr) | ADJ-NOUN → NOUN-ADJ | "big house" → "maison grand" |
| English | German (de) | ADJ-NOUN (no change) | "big house" → "groß Haus" |

### Lexicon Coverage

- **70+ words** across multiple categories:
  - Determiners (the, a, an)
  - Pronouns (he, she, they, etc.)
  - Nouns (house, dog, cat, book, etc.)
  - Adjectives (big, small, red, blue, etc.)
  - Verbs (is, are, runs, eats, etc.)
  - Adverbs (quickly, slowly, well, etc.)

---

## 📁 Project Structure

```
windsurf-project/
├── app.py                          # Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── templates/
│   └── index.html                  # Web interface template
└── translation/
    ├── __init__.py                 # Package initializer
    ├── hutchins_translator_dynamic.py  # Core translator
    └── README.md                   # Detailed MT documentation
```

---

## 🔧 Extending the System

### Add New Languages

1. **Update lexicon** in `hutchins_translator_dynamic.py`:
   ```python
   'house': {'es': 'casa', 'fr': 'maison', 'de': 'Haus', 'it': 'casa'}
   ```

2. **Add grammar rules** if needed:
   ```python
   {
       'name': 'italian_adj_reorder',
       'source_pattern': ['ADJ', 'NOUN'],
       'target_pattern': [1, 0],
       'lang_pair': [('en', 'it')]
   }
   ```

3. **Update Flask app** in `app.py`:
   ```python
   SUPPORTED_LANGUAGES = {
       'es': 'Spanish',
       'fr': 'French',
       'de': 'German',
       'it': 'Italian'  # Add this
   }
   ```

### Add New Words Dynamically

Edit `setup_default_lexicon()` in `translation/hutchins_translator_dynamic.py`:

```python
'word': {'es': 'palabra', 'fr': 'mot', 'de': 'Wort', 'pos': 'NOUN'}
```

---

## 🎓 Educational Value

This project demonstrates:

✅ **Rule-based MT**: Understand linguistic transformations  
✅ **Multi-stage pipeline**: See how translation happens step-by-step  
✅ **Cross-linguistic patterns**: Compare grammar differences  
✅ **NLP integration**: spaCy for automatic linguistic analysis  
✅ **Web development**: Flask backend + modern HTML/CSS frontend  

---

## 📖 Technical Details

### Technologies Used

- **Backend**: Flask 3.0+ (Python web framework)
- **NLP**: spaCy 3.7+ (linguistic analysis)
- **Frontend**: HTML5, CSS3 (responsive design)
- **Translation**: Rule-based Hutchins MT approach

### Key Algorithms

1. **POS Tagging**: spaCy's statistical models
2. **Pattern Matching**: Sliding window for grammar rules
3. **Lexical Lookup**: Dictionary-based translation
4. **Surface Realization**: Capitalization + punctuation rules

---

## ⚠️ Limitations

This is an **educational implementation**. Production systems require:

- ✗ Larger lexicons (10,000+ words)
- ✗ Advanced morphology (conjugation, declension)
- ✗ Context-aware translation
- ✗ Idiomatic expressions
- ✗ Word sense disambiguation
- ✗ Neural MT models for better quality

---

## 📝 Example Translations

### Spanish
```
Input:  "the big house"
Stage 1: [the/DET, big/ADJ, house/NOUN]
Stage 2: [the/DET, house/NOUN, big/ADJ]  ← Reordered
Stage 3: "El casa grande."
```

### French
```
Input:  "the small cat"
Stage 1: [the/DET, small/ADJ, cat/NOUN]
Stage 2: [the/DET, cat/NOUN, small/ADJ]  ← Reordered
Stage 3: "Le chat petit."
```

### German
```
Input:  "the red car"
Stage 1: [the/DET, red/ADJ, car/NOUN]
Stage 2: [the/DET, red/ADJ, car/NOUN]  ← No reordering
Stage 3: "Das rot Auto."
```

---

## 🤝 Contributing

To contribute:
1. Add more words to the lexicon
2. Implement additional grammar rules
3. Support more language pairs
4. Improve the UI/UX

---

## 📄 License

Educational use - MIT License

---

## 📚 Further Reading

- [Hutchins MT Documentation](translation/README.md) - Detailed MT theory
- [spaCy Documentation](https://spacy.io/) - NLP library
- [Flask Documentation](https://flask.palletsprojects.com/) - Web framework

---

## 🎯 Quick Start

```powershell
# One-line setup
python -m venv .venv && .\.venv\Scripts\Activate && pip install -r requirements.txt && python -m spacy download en_core_web_sm

# Run
python app.py

# Open browser
start http://127.0.0.1:89898
```

---

**Built with ❤️ for learning Machine Translation**
