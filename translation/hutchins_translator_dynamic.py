import spacy
from typing import List, Tuple, Dict

class DynamicHutchinsTranslator:
    """
    Enhanced Hutchins translator using spaCy for dynamic POS tagging
    and linguistic analysis instead of manual word-by-word lookup.
    """
    
    def __init__(self, source_lang='en', target_lang='es'):
        """Initialize with spaCy models for automatic analysis."""
        self.source_lang = source_lang
        self.target_lang = target_lang
        
        # Load spaCy models
        try:
            if source_lang == 'en':
                self.nlp_source = spacy.load('en_core_web_sm')
            elif source_lang == 'es':
                self.nlp_source = spacy.load('es_core_news_sm')
        except OSError:
            print(f"Please install spaCy model: python -m spacy download en_core_web_sm")
            self.nlp_source = None
        
        # Translation lexicon (can be extended or loaded from external source)
        self.lexicon = self.setup_default_lexicon()
        self.grammar_rules = self.setup_grammar_rules()
    
    def setup_default_lexicon(self) -> Dict:
        """Set up basic lexicon - can be replaced with external dictionary API."""
        return {
            'en': {
                # Determiners
                'the': {'es': 'el', 'fr': 'le', 'de': 'das', 'pos': 'DET'},
                'a': {'es': 'un', 'fr': 'un', 'de': 'ein', 'pos': 'DET'},
                'an': {'es': 'un', 'fr': 'un', 'de': 'ein', 'pos': 'DET'},
                
                # Pronouns
                'he': {'es': 'él', 'fr': 'il', 'de': 'er', 'pos': 'PRON'},
                'she': {'es': 'ella', 'fr': 'elle', 'de': 'sie', 'pos': 'PRON'},
                'i': {'es': 'yo', 'fr': 'je', 'de': 'ich', 'pos': 'PRON'},
                'you': {'es': 'tú', 'fr': 'tu', 'de': 'du', 'pos': 'PRON'},
                'we': {'es': 'nosotros', 'fr': 'nous', 'de': 'wir', 'pos': 'PRON'},
                'they': {'es': 'ellos', 'fr': 'ils', 'de': 'sie', 'pos': 'PRON'},
                'it': {'es': 'ello', 'fr': 'il', 'de': 'es', 'pos': 'PRON'},
                
                # Nouns
                'house': {'es': 'casa', 'fr': 'maison', 'de': 'Haus', 'pos': 'NOUN'},
                'dog': {'es': 'perro', 'fr': 'chien', 'de': 'Hund', 'pos': 'NOUN'},
                'cat': {'es': 'gato', 'fr': 'chat', 'de': 'Katze', 'pos': 'NOUN'},
                'car': {'es': 'coche', 'fr': 'voiture', 'de': 'Auto', 'pos': 'NOUN'},
                'book': {'es': 'libro', 'fr': 'livre', 'de': 'Buch', 'pos': 'NOUN'},
                'table': {'es': 'mesa', 'fr': 'table', 'de': 'Tisch', 'pos': 'NOUN'},
                'chair': {'es': 'silla', 'fr': 'chaise', 'de': 'Stuhl', 'pos': 'NOUN'},
                'man': {'es': 'hombre', 'fr': 'homme', 'de': 'Mann', 'pos': 'NOUN'},
                'woman': {'es': 'mujer', 'fr': 'femme', 'de': 'Frau', 'pos': 'NOUN'},
                'boy': {'es': 'niño', 'fr': 'garçon', 'de': 'Junge', 'pos': 'NOUN'},
                'girl': {'es': 'niña', 'fr': 'fille', 'de': 'Mädchen', 'pos': 'NOUN'},
                'friend': {'es': 'amigo', 'fr': 'ami', 'de': 'Freund', 'pos': 'NOUN'},
                'buddy': {'es': 'amigo', 'fr': 'copain', 'de': 'Kumpel', 'pos': 'NOUN'},
                'hello': {'es': 'hola', 'fr': 'bonjour', 'de': 'hallo', 'pos': 'NOUN'},
                
                # Adjectives
                'big': {'es': 'grande', 'fr': 'grand', 'de': 'groß', 'pos': 'ADJ'},
                'small': {'es': 'pequeño', 'fr': 'petit', 'de': 'klein', 'pos': 'ADJ'},
                'red': {'es': 'rojo', 'fr': 'rouge', 'de': 'rot', 'pos': 'ADJ'},
                'blue': {'es': 'azul', 'fr': 'bleu', 'de': 'blau', 'pos': 'ADJ'},
                'green': {'es': 'verde', 'fr': 'vert', 'de': 'grün', 'pos': 'ADJ'},
                'yellow': {'es': 'amarillo', 'fr': 'jaune', 'de': 'gelb', 'pos': 'ADJ'},
                'black': {'es': 'negro', 'fr': 'noir', 'de': 'schwarz', 'pos': 'ADJ'},
                'white': {'es': 'blanco', 'fr': 'blanc', 'de': 'weiß', 'pos': 'ADJ'},
                'old': {'es': 'viejo', 'fr': 'vieux', 'de': 'alt', 'pos': 'ADJ'},
                'new': {'es': 'nuevo', 'fr': 'nouveau', 'de': 'neu', 'pos': 'ADJ'},
                'good': {'es': 'bueno', 'fr': 'bon', 'de': 'gut', 'pos': 'ADJ'},
                'bad': {'es': 'malo', 'fr': 'mauvais', 'de': 'schlecht', 'pos': 'ADJ'},
                
                # Verbs
                'is': {'es': 'está', 'fr': 'est', 'de': 'ist', 'pos': 'VERB'},
                'are': {'es': 'están', 'fr': 'sont', 'de': 'sind', 'pos': 'VERB'},
                'am': {'es': 'estoy', 'fr': 'suis', 'de': 'bin', 'pos': 'VERB'},
                'was': {'es': 'estaba', 'fr': 'était', 'de': 'war', 'pos': 'VERB'},
                'were': {'es': 'estaban', 'fr': 'étaient', 'de': 'waren', 'pos': 'VERB'},
                'eats': {'es': 'come', 'fr': 'mange', 'de': 'isst', 'pos': 'VERB'},
                'eat': {'es': 'comer', 'fr': 'manger', 'de': 'essen', 'pos': 'VERB'},
                'runs': {'es': 'corre', 'fr': 'court', 'de': 'läuft', 'pos': 'VERB'},
                'run': {'es': 'correr', 'fr': 'courir', 'de': 'laufen', 'pos': 'VERB'},
                'walks': {'es': 'camina', 'fr': 'marche', 'de': 'geht', 'pos': 'VERB'},
                'walk': {'es': 'caminar', 'fr': 'marcher', 'de': 'gehen', 'pos': 'VERB'},
                'reads': {'es': 'lee', 'fr': 'lit', 'de': 'liest', 'pos': 'VERB'},
                'read': {'es': 'leer', 'fr': 'lire', 'de': 'lesen', 'pos': 'VERB'},
                'reading': {'es': 'leyendo', 'fr': 'lisant', 'de': 'lesend', 'pos': 'VERB'},
                'writes': {'es': 'escribe', 'fr': 'écrit', 'de': 'schreibt', 'pos': 'VERB'},
                'write': {'es': 'escribir', 'fr': 'écrire', 'de': 'schreiben', 'pos': 'VERB'},
                'sleeps': {'es': 'duerme', 'fr': 'dort', 'de': 'schläft', 'pos': 'VERB'},
                'sleep': {'es': 'dormir', 'fr': 'dormir', 'de': 'schlafen', 'pos': 'VERB'},
                
                # Adverbs
                'quickly': {'es': 'rápidamente', 'fr': 'rapidement', 'de': 'schnell', 'pos': 'ADV'},
                'slowly': {'es': 'lentamente', 'fr': 'lentement', 'de': 'langsam', 'pos': 'ADV'},
                'well': {'es': 'bien', 'fr': 'bien', 'de': 'gut', 'pos': 'ADV'},
                'badly': {'es': 'mal', 'fr': 'mal', 'de': 'schlecht', 'pos': 'ADV'},
                'very': {'es': 'muy', 'fr': 'très', 'de': 'sehr', 'pos': 'ADV'}
            }
        }
    
    def setup_grammar_rules(self) -> List:
        """Grammar transformation rules for different language pairs."""
        return [
            # English ADJ-NOUN → Romance languages NOUN-ADJ (Spanish, French)
            {
                'name': 'adj_noun_reorder',
                'source_pattern': ['ADJ', 'NOUN'],
                'target_pattern': [1, 0],  # Swap positions
                'lang_pair': [('en', 'es'), ('en', 'fr')]  # Applies to Spanish and French
            },
            # German keeps ADJ-NOUN order (no reordering needed)
            {
                'name': 'adj_noun_no_reorder',
                'source_pattern': ['ADJ', 'NOUN'],
                'target_pattern': [0, 1],  # Keep original order
                'lang_pair': [('en', 'de')]
            }
        ]
    
    def analyze_with_spacy(self, text: str) -> List[Tuple[str, str, str]]:
        """
        Use spaCy to automatically analyze text and extract:
        - Token (word)
        - POS tag
        - Dependency relation
        """
        if not self.nlp_source:
            raise RuntimeError("spaCy model not loaded")
        
        doc = self.nlp_source(text)
        analyzed = []
        
        for token in doc:
            # Map spaCy POS tags to simplified tags
            pos = self.map_spacy_pos(token.pos_)
            analyzed.append((token.text, pos, token.dep_))
        
        return analyzed
    
    def map_spacy_pos(self, spacy_pos: str) -> str:
        """Map spaCy POS tags to simplified categories."""
        pos_mapping = {
            'DET': 'DET',
            'NOUN': 'NOUN',
            'PROPN': 'NOUN',
            'ADJ': 'ADJ',
            'VERB': 'VERB',
            'ADV': 'ADV',
            'ADP': 'PREP',
            'PRON': 'PRON',
            'CONJ': 'CONJ',
            'CCONJ': 'CONJ'
        }
        return pos_mapping.get(spacy_pos, 'NOUN')
    
    def apply_grammar_rules(self, analyzed_text: List[Tuple]) -> List[Tuple]:
        """Apply grammar transformation rules based on POS patterns."""
        result = list(analyzed_text)
        
        for rule in self.grammar_rules:
            # Support both single tuple and list of tuples for lang_pair
            lang_pairs = rule['lang_pair'] if isinstance(rule['lang_pair'], list) else [rule['lang_pair']]
            if (self.source_lang, self.target_lang) not in lang_pairs:
                continue
            
            pattern = rule['source_pattern']
            target_pattern = rule['target_pattern']
            
            # Scan for pattern matches
            i = 0
            while i <= len(result) - len(pattern):
                # Extract POS sequence
                pos_window = [item[1] for item in result[i:i+len(pattern)]]
                
                if pos_window == pattern:
                    # Apply transformation
                    matched_items = result[i:i+len(pattern)]
                    reordered = [matched_items[idx] for idx in target_pattern]
                    result[i:i+len(pattern)] = reordered
                    i += len(pattern)
                else:
                    i += 1
        
        return result
    
    def translate_word(self, word: str, pos: str) -> str:
        """Translate a word using the lexicon."""
        word_lower = word.lower()
        
        if word_lower in self.lexicon.get(self.source_lang, {}):
            entry = self.lexicon[self.source_lang][word_lower]
            return entry.get(self.target_lang, word)
        
        # Fallback: return original word if not in lexicon
        return f"[{word}]"  # Mark untranslated words
    
    def translate(self, text: str) -> str:
        """
        Translate text using dynamic spaCy analysis + Hutchins approach.
        
        Steps:
        1. Analyze with spaCy (automatic POS tagging)
        2. Apply grammar transformation rules
        3. Translate words using lexicon
        4. Generate output text
        """
        # Step 1: Dynamic analysis with spaCy
        analyzed = self.analyze_with_spacy(text)
        print(f"\n1. Analysis (spaCy): {analyzed}")
        
        # Step 2: Apply grammar rules
        transformed = self.apply_grammar_rules(analyzed)
        print(f"2. After grammar rules: {transformed}")
        
        # Step 3: Translate words
        translated_words = []
        for word, pos, _ in transformed:
            translated = self.translate_word(word, pos)
            translated_words.append(translated)
        
        print(f"3. Translated words: {translated_words}")
        
        # Step 4: Generate output
        output = ' '.join(translated_words).capitalize()
        if not any(output.endswith(p) for p in ['.', '!', '?']):
            output += '.'
        
        print(f"4. Final output: {output}")
        
        return output
    
    def add_word(self, word: str, translation: str, pos: str):
        """Dynamically add new words to the lexicon."""
        if self.source_lang not in self.lexicon:
            self.lexicon[self.source_lang] = {}
        
        self.lexicon[self.source_lang][word.lower()] = {
            self.target_lang: translation,
            'pos': pos.upper()
        }


def main():
    print("=" * 60)
    print("Dynamic Hutchins Translator with spaCy")
    print("=" * 60)
    print("\nThis translator uses spaCy for automatic POS tagging")
    print("and applies Hutchins MT approach (Analysis → Transfer → Generation)")
    print("\nCommands:")
    print("  - Type a sentence to translate")
    print("  - Type 'add' to add a new word to the lexicon")
    print("  - Type 'quit' or 'exit' to stop")
    print("=" * 60)
    
    # Create translator
    translator = DynamicHutchinsTranslator(source_lang='en', target_lang='es')
    
    while True:
        print("\n" + "-" * 60)
        user_input = input("\nEnter English text (or command): ").strip()
        
        if not user_input:
            continue
        
        # Check for exit commands
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        # Check for add word command
        if user_input.lower() == 'add':
            print("\n📝 Add a new word to the lexicon:")
            word = input("  English word: ").strip()
            translation = input("  Spanish translation: ").strip()
            pos = input("  POS tag (NOUN/VERB/ADJ/ADV/DET): ").strip().upper()
            
            translator.add_word(word, translation, pos)
            print(f"  ✓ Added: {word} → {translation} ({pos})")
            continue
        
        # Translate the input
        try:
            print(f"\n{'='*60}")
            print(f"Input (English): {user_input}")
            print(f"{'='*60}")
            
            translation = translator.translate(user_input)
            print(f"\n✓ Translation (Spanish): {translation}")
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Make sure spaCy is installed: pip install spacy")
            print("And download the model: python -m spacy download en_core_web_sm")


if __name__ == "__main__":
    main()
