"""Command-line text translator using the googletrans library."""

import sys

import googletrans
from googletrans import Translator


def main():
    print("=== Language Translation Tool ===")
    text = input("Enter text to translate: ").strip()

    if not text:
        print("Please enter some text to translate.")
        return

    show_languages = input("Show supported language codes? (y/N): ").strip().lower()
    if show_languages == "y":
        print("\nSupported languages:")
        for code, language in sorted(googletrans.LANGUAGES.items()):
            print(f"  {code}: {language}")

    dest_lang = input(
        "\nEnter target language code (e.g. 'fr' for French, 'es' for Spanish): "
    ).strip().lower()

    if dest_lang not in googletrans.LANGUAGES:
        print(f"Unsupported language code: {dest_lang!r}")
        print("Run the program again and choose a code from the supported list.")
        return

    try:
        translator = Translator()
        result = translator.translate(text, dest=dest_lang)
        language_name = googletrans.LANGUAGES.get(dest_lang, dest_lang)

        print("\nOriginal text:", text)
        print(f"Translated text ({language_name}):", result.text)
    except Exception as error:
        print(f"Translation failed: {error}", file=sys.stderr)
        print(
            "Check your internet connection and try again. "
            "The unofficial googletrans service may also be temporarily unavailable.",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
