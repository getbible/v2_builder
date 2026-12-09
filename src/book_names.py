"""Offline display names keyed by stable getBible book number."""

import json
from pathlib import Path


def _language_key(tag):
    # Match equivalent spellings without discarding script or region subtags.
    return tag.strip().replace('_', '-').casefold()


def resolve_book_names(conf_dir, abbreviation, language, corrected_language):
    """Merge the edition, source language and corrected language on a per-book basis."""
    conf = Path(conf_dir)
    language_sources = {}
    sources_file = conf / 'bookNameSources.json'
    if sources_file.is_file():
        with sources_file.open(encoding='utf-8') as source:
            for tag, edition in json.load(source).items():
                if not isinstance(edition, str) or not edition.strip():
                    raise ValueError(f"{sources_file}: {tag!r} must name a book-name table")
                if not (conf / f"books_{edition}.json").is_file():
                    raise ValueError(f"{sources_file}: {tag!r} refers to missing books_{edition}.json")
                language_sources[_language_key(tag)] = edition

    edition_path = conf / ('books_' + abbreviation + '.json')
    sources = (abbreviation if edition_path.is_file() else None,
               language_sources.get(_language_key(language)),
               language_sources.get(_language_key(corrected_language)))
    names = {}
    # Read each distinct source once. A higher-priority name overrides one for the same book.
    for edition in reversed(list(dict.fromkeys(sources))):
        if edition:
            with (conf / ('books_' + edition + '.json')).open(encoding='utf-8') as source:
                for number, name in json.load(source).items():
                    if isinstance(name, str) and name.strip():
                        names[number] = name
    return names
