import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from src.book_names import EditionBookNames, resolve_book_names


CONF = Path(__file__).resolve().parents[1] / 'conf'


class BookNamesTest(unittest.TestCase):
    def test_german_editions_share_names_and_keep_their_spellings(self):
        schlachter = resolve_book_names(CONF, 'schlachter', 'de', 'de')
        luther = resolve_book_names(CONF, 'luther1545', 'de', 'de')
        self.assertEqual(len(schlachter), 66)
        self.assertEqual(schlachter['1'], '1. Mose')
        self.assertEqual(luther['1'], '1. Mose')
        self.assertEqual(schlachter['19'], 'Psalmen')
        self.assertEqual(luther['19'], 'Psalm')

    def test_dutch_and_unmapped_books(self):
        names = resolve_book_names(CONF, 'statenvertalinga', 'nl', 'nl')
        self.assertEqual(names['40'], 'Mattheüs')
        self.assertEqual(names['67'], '3 Ezra')
        self.assertNotIn('1000000', names)
        self.assertEqual(resolve_book_names(CONF, 'unknown', 'und', 'und'), {})

    def test_invalid_language_source_identifies_the_registry_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            conf = Path(directory)
            for source, message in [(None, 'must name'), (' ', 'must name'), ('absent', 'missing books_absent')]:
                with self.subTest(source=source):
                    (conf / 'bookNameSources.json').write_text(json.dumps({'de': source}), encoding='utf-8')
                    with self.assertRaisesRegex(ValueError, f"bookNameSources.json: 'de' .*{message}"):
                        resolve_book_names(conf, 'edition', 'de', 'de')

    def test_raw_tag_precedes_corrected_tag_and_subtags_stay_distinct(self):
        with tempfile.TemporaryDirectory() as directory:
            conf = Path(directory)
            tables = {
                'bookNameSources': {'lzh': 'classical', 'zh': 'general', 'zh-Hant': 'traditional'},
                'books_classical': {'1': 'classical title', '2': None, '3': '  '},
                'books_general': {'1': 'general title', '2': 'second title'},
                'books_traditional': {'1': 'traditional title'},
            }
            for filename, data in tables.items():
                (conf / (filename + '.json')).write_text(json.dumps(data), encoding='utf-8')

            names = resolve_book_names(conf, 'edition', 'lzh', 'zh')
            self.assertEqual(names, {'1': 'classical title', '2': 'second title'})
            self.assertEqual(resolve_book_names(conf, 'edition', ' zh_HANT ', 'zh_HANT'),
                             {'1': 'traditional title'})
            self.assertEqual(resolve_book_names(conf, 'edition', 'zh-Hans', 'zh-Hans'), {})

            (conf / 'bookNameSources.json').unlink()
            self.assertEqual(resolve_book_names(conf, 'classical', 'lzh', 'zh'), {'1': 'classical title'})
            self.assertEqual(resolve_book_names(conf, 'edition', 'lzh', 'zh'), {})


class PublishedBookNamesTest(unittest.TestCase):
    def test_published_names_only_fill_local_misses(self):
        def row(number, name, abbreviation='edition'):
            return {'nr': number, 'abbreviation': abbreviation, 'name': name}

        rows = {
            '1': row(1, 'Published before local override'),
            '2': row(2, 'Published name'),
            '3': row(4, 'Wrong number'),
            '4': row(4, 'Wrong edition', 'other'),
            '5': row(5, '  '),
            '6': row(6, None),
            '7': row(7, '\ud800'),
            '8': row('8', 'String number'),
            '9': [],
            '10': {'name': 'Unidentified'},
        }
        with patch('src.book_names.urlopen') as fetch:
            response = fetch.return_value.__enter__.return_value
            response.status = 200
            response.read.return_value = json.dumps(rows).encode()
            resolver = EditionBookNames('edition', {'1': 'Local name'})
            self.assertEqual(resolver.for_book(1, 'Default'), 'Local name')
            fetch.assert_not_called()
            self.assertEqual(resolver.for_book(2, 'Default'), 'Published name')
            self.assertEqual(resolver.for_book(1, 'Default'), 'Local name')
            for number in range(3, 12):
                self.assertEqual(resolver.for_book(number, 'Default'), 'Default')
            fetch.assert_called_once()
            self.assertEqual(fetch.call_args.args[0].full_url, 'https://api.getbible.net/v2/edition/books.json')
            self.assertGreater(fetch.call_args.kwargs['timeout'], 0)

    def test_unusable_published_index_falls_back_without_retries(self):
        url = 'https://api.getbible.net/v2/edition/books.json'
        failures = [HTTPError(url, 404, 'not found', {}, None), URLError('offline'), TimeoutError()]
        payloads = [b'not JSON', b'[]', b'{"status":404}', b'x' * (4 * 1024 * 1024 + 1)]
        with patch('sys.stderr', new_callable=io.StringIO) as stderr:
            for error_or_payload in failures + payloads:
                with self.subTest(kind=type(error_or_payload).__name__), patch('src.book_names.urlopen') as fetch:
                    if isinstance(error_or_payload, Exception):
                        fetch.side_effect = error_or_payload
                    else:
                        response = fetch.return_value.__enter__.return_value
                        response.status = 200
                        response.read.return_value = error_or_payload
                    resolver = EditionBookNames('edition', {'1': 'Local'})
                    self.assertEqual(resolver.for_book(2, 'First native title'), 'First native title')
                    self.assertEqual(resolver.for_book(3, 'Second native title'), 'Second native title')
                    self.assertEqual(resolver.for_book(1, 'Unused'), 'Local')
                    fetch.assert_called_once()
            self.assertEqual(stderr.getvalue(), '')


if __name__ == '__main__':
    unittest.main()
