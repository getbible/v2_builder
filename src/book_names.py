"""Local and published display names keyed by stable getBible book number."""

import json
import re
from http.client import HTTPException
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen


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


class EditionBookNames:
    """Consult the edition's published v2 index once, on the first local miss."""

    def __init__(self, abbreviation, local_names):
        self.abbreviation = abbreviation
        self.local_names = local_names
        self.published = None

    def for_book(self, number, default):
        key = str(number)
        if key in self.local_names:
            return self.local_names[key]
        if self.published is None:
            self.published = self._fetch_published()
        return self.published.get(key, default)

    def _fetch_published(self):
        url = 'https://api.getbible.net/v2/{}/books.json'.format(quote(self.abbreviation, safe=''))
        request = Request(url, headers={'Accept': 'application/json', 'User-Agent': 'getBible-v2-builder/2'})
        limit = 4 * 1024 * 1024
        try:
            with urlopen(request, timeout=15) as response:
                if response.status != 200:
                    raise ValueError('HTTP status {}'.format(response.status))
                data = response.read(limit + 1)
            if len(data) > limit:
                raise ValueError('book index exceeds 4 MiB')
            rows = json.loads(data)
            if not isinstance(rows, dict):
                raise ValueError('expected an object keyed by book number')
        except (HTTPException, OSError, ValueError, RecursionError):
            return {}

        names = {}
        for key, row in rows.items():
            if not isinstance(row, dict) or row.get('abbreviation') != self.abbreviation:
                continue
            number = row.get('nr')
            if type(number) is not int or number <= 0 or str(number) != key:
                continue
            name = row.get('name')
            if isinstance(name, str) and name.strip() and not re.search(r'[\ud800-\udfff]', name):
                names[key] = name
        return names
