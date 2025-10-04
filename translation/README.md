# Hutchins Machine Translation System

An educational implementation of the **Hutchins Machine Translation procedure** - a classic rule-based approach to machine translation. This system demonstrates the three-stage translation process with detailed visualization of each step.

## 🎯 Overview

This implementation follows the **Hutchins approach** to Machine Translation, which uses:
- **Rule-based translation** (not statistical/neural)
- **Three-stage pipeline**: Analysis → Transfer → Generation
- **Linguistic structure** as an intermediate representation

---

## 📊 Hutchins MT Procedure - Mermaid Diagram

### Complete Translation Pipeline

```mermaid
flowchart TD
    Start([Source Text: English]) --> Stage1[STAGE 1: ANALYSIS]
    
    Stage1 --> A1[Tokenization]
    A1 --> A2[Morphological Analysis]
    A2 --> A3[POS Tagging]
    A3 --> A4[Syntactic Parsing]
    A4 --> Structure1[(Linguistic Structure<br/>Source Language)]
    
    Structure1 --> Stage2[STAGE 2: TRANSFER]
    
    Stage2 --> T1[Pattern Matching]
    T1 --> T2[Apply Transfer Rules]
    T2 --> T3[Structural Reordering]
    T3 --> Structure2[(Linguistic Structure<br/>Target Language)]
    
    Structure2 --> Stage3[STAGE 3: GENERATION]
    
    Stage3 --> G1[Lexical Translation]
    G1 --> G2[Morphological Generation]
    G2 --> G3[Surface Realization]
    G3 --> End([Target Text: Spanish])
    
    style Stage1 fill:#e1f5ff
    style Stage2 fill:#fff4e1
    style Stage3 fill:#e8f5e9
    style Structure1 fill:#f3e5f5
    style Structure2 fill:#f3e5f5
```

### Detailed Stage Breakdown

```mermaid
graph LR
    subgraph "STAGE 1: ANALYSIS"
        A[Input: 'the big house'] --> B[Tokenize]
        B --> C[POS Tag]
        C --> D["Output:<br/>[('the', DET),<br/>('big', ADJ),<br/>('house', NOUN)]"]
    end
    
    subgraph "STAGE 2: TRANSFER"
        D --> E[Apply Rules]
        E --> F[ADJ-NOUN → NOUN-ADJ]
        F --> G["Output:<br/>[('the', DET),<br/>('house', NOUN),<br/>('big', ADJ)]"]
    end
    
    subgraph "STAGE 3: GENERATION"
        G --> H[Lexical Lookup]
        H --> I[the→el, house→casa,<br/>big→grande]
        I --> J[Output: 'El casa grande.']
    end
    
    style A fill:#bbdefb
    style D fill:#fff9c4
    style G fill:#fff9c4
    style J fill:#c8e6c9
```

### Example Translation Flow

```mermaid
sequenceDiagram
    participant User
    participant Analysis
    participant Transfer
    participant Generation
    participant Lexicon
    participant Rules
    
    User->>Analysis: Input: "the big house"
    Analysis->>Analysis: Tokenize & POS Tag
    Analysis->>Transfer: [('the', DET), ('big', ADJ), ('house', NOUN)]
    
    Transfer->>Rules: Check transfer rules
    Rules-->>Transfer: ADJ-NOUN reordering rule
    Transfer->>Transfer: Apply reordering
    Transfer->>Generation: [('the', DET), ('house', NOUN), ('big', ADJ)]
    
    Generation->>Lexicon: Translate 'the'
    Lexicon-->>Generation: 'el'
    Generation->>Lexicon: Translate 'house'
    Lexicon-->>Generation: 'casa'
    Generation->>Lexicon: Translate 'big'
    Lexicon-->>Generation: 'grande'
    
    Generation->>Generation: Format output
    Generation->>User: "El casa grande."
```

### System Architecture

```mermaid
classDiagram
    class HutchinsEducational {
        +source_lang: str
        +target_lang: str
        +lexicon: Dict
        +transfer_rules: List
        +nlp: spaCy
        +stage1_analysis(text)
        +stage2_transfer(analyzed)
        +stage3_generation(transferred)
        +translate(text)
        +add_word_to_lexicon(word, translation, pos)
    }
    
    class Lexicon {
        +Dict~word, translation~
        +lookup(word)
        +add_entry(word, translation, pos)
    }
    
    class TransferRules {
        +List~Rule~
        +pattern: List
        +transformation: List
        +apply_rule(structure)
    }
    
    class spaCy {
        +tokenize()
        +pos_tag()
        +parse()
    }
    
    HutchinsEducational --> Lexicon
    HutchinsEducational --> TransferRules
    HutchinsEducational --> spaCy
```

---

## 🚀 Installation & Usage

### Requirements

```bash
# Install dependencies
pip install -r requirements.txt

# Download spaCy English model
python -m spacy download en_core_web_sm
```

### Run the Translator

```bash
cd translation
python hutchins_translator_dynamic.py
```

### Interactive Commands

- **Translate**: Type any English sentence
- **Add word**: Type `add` to add new words to lexicon
- **View rules**: Type `rules` to see transfer rules
- **Exit**: Type `quit` or `exit`

### Example Session

```
Enter English text: the big house

STAGE 1: ANALYSIS
  Token           POS        Dependency
  the             DET        det
  big             ADJ        amod
  house           NOUN       ROOT

STAGE 2: TRANSFER
  Rule: ADJ-NOUN Reordering
  ✓ Match found: [('big', ADJ), ('house', NOUN)]
  → Reordered to: [('house', NOUN), ('big', ADJ)]

STAGE 3: GENERATION
  the (DET) → el
  house (NOUN) → casa
  big (ADJ) → grande

FINAL TRANSLATION: El casa grande.
```

---

## 📚 How It Works

### Stage 1: Analysis
Converts raw text into linguistic structure:
- **Tokenization**: Split into words
- **POS Tagging**: Identify grammatical categories (using spaCy)
- **Parsing**: Identify syntactic relationships

### Stage 2: Transfer
Transforms source structure to target structure:
- **Pattern Matching**: Find matching grammatical patterns
- **Rule Application**: Apply transformation rules
- **Reordering**: Adjust word order for target language

Example: English `ADJ NOUN` → Spanish `NOUN ADJ`

### Stage 3: Generation
Produces natural target language text:
- **Lexical Translation**: Word-by-word lookup
- **Morphological Generation**: Apply correct word forms
- **Surface Realization**: Formatting, capitalization, punctuation

---

## 🔧 Extending the System

### Add New Words Dynamically

```python
# While running, type 'add' and enter:
English word: hello
Spanish translation: hola
POS: NOUN
```

### Add Transfer Rules (in code)

```python
new_rule = {
    'name': 'Your Rule Name',
    'description': 'Rule description',
    'source_pattern': ['POS1', 'POS2'],
    'target_pattern': [1, 0],  # Swap positions
    'example': 'example transformation'
}
translator.transfer_rules.append(new_rule)
```

---

## 📖 Educational Value

This implementation is designed for **learning** the Hutchins MT procedure:

✅ **Clear visualization** of each stage  
✅ **Step-by-step output** showing transformations  
✅ **Rule-based approach** (not black-box neural MT)  
✅ **Interactive learning** - add words and see results  
✅ **Well-documented code** with explanations  

---

## ⚠️ Limitations

This is an **educational implementation**. Production systems require:
- Larger lexicons (thousands of words)
- More sophisticated transfer rules
- Morphological analysis and generation
- Handling of idioms and exceptions
- Word sense disambiguation
- Context-aware translation

---

## 📄 License

Educational use - MIT License
