# Language Translation Tool

A command-line application that translates user-provided text into a selected target language using the unofficial `googletrans` Python library, which accesses Google Translate.

## Features
- Accepts text from the command line
- Selects a target language using its language code (for example, `fr` for French or `es` for Spanish)
- Displays the original text and translated result
- Optionally lists language codes supported by the installed library
- Handles empty input, unsupported language codes, and translation/network errors

## Requirements
- Python 3.8 or newer
- Internet connection

## Setup

Clone the repository:

```bash
git clone https://github.com/umershahid8901-sup/language-translation-tool.git
cd language-translation-tool
```

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python language_translator.py
```

Enter the text, then enter a target language code. Choose `y` when asked whether to display supported language codes.

## Example

```text
Enter text to translate: Good morning
Enter target language code (e.g. 'fr' for French, 'es' for Spanish): fr

Original text: Good morning
Translated text (French): Bonjour
```

The exact translation may vary.

## Notes and limitations
- `googletrans` is an unofficial library, not an official Google Cloud Translation API client. It may stop working if the upstream service changes or applies rate limits.
- Translation requires an active internet connection.
- Do not rely on this tool for legal, medical, or other high-stakes translations without qualified human review.

## Project structure
- `language_translator.py` — command-line translation application
- `requirements.txt` — Python dependency
