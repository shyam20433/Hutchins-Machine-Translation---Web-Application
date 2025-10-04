from flask import Flask, render_template, request
from translation.hutchins_translator_dynamic import DynamicHutchinsTranslator

app = Flask(__name__)

# Language configuration
SUPPORTED_LANGUAGES = {
    'es': 'Spanish',
    'fr': 'French',
    'de': 'German'
}


def generate_translation_steps(text: str, target_lang: str):
    # Create translator instance for the selected language
    translator = DynamicHutchinsTranslator(source_lang='en', target_lang=target_lang)
    
    # Stage 1: Analysis
    analysis = translator.analyze_with_spacy(text)

    # Stage 2: Transfer (apply grammar rules)
    transferred = translator.apply_grammar_rules(analysis)

    # Stage 3: Generation (lexical translation + surface realization)
    gen_rows = []
    translated_words = []
    for word, pos, dep in transferred:
        translated = translator.translate_word(word, pos)
        gen_rows.append({
            'source': word,
            'pos': pos,
            'dep': dep,
            'translated': translated,
        })
        translated_words.append(translated)

    final = ' '.join(translated_words).capitalize()
    if not any(final.endswith(p) for p in ['.', '!', '?']):
        final += '.'

    return analysis, transferred, gen_rows, final


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    text = ''
    target_lang = 'es'  # Default to Spanish

    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        target_lang = request.form.get('target_lang', 'es')
        
        # Validate target language
        if target_lang not in SUPPORTED_LANGUAGES:
            target_lang = 'es'
        
        if text:
            try:
                analysis, transferred, gen_rows, final = generate_translation_steps(text, target_lang)
                result = {
                    'analysis': analysis,                 # List[ (token, pos, dep) ]
                    'transferred': transferred,           # List[ (token, pos, dep) ]
                    'generation_rows': gen_rows,          # List[ {source,pos,dep,translated} ]
                    'final': final,
                    'target_lang': SUPPORTED_LANGUAGES[target_lang],
                    'target_lang_code': target_lang
                }
            except Exception as e:
                error = str(e)
        else:
            error = 'Please enter some text to translate.'

    return render_template('index.html', 
                         result=result, 
                         text=text, 
                         error=error,
                         target_lang=target_lang,
                         supported_languages=SUPPORTED_LANGUAGES)


if __name__ == '__main__':
    # Run the Flask development server
    app.run(host='127.0.0.1', port=89898, debug=True)
