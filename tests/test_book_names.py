import json
import tempfile
import unittest
from pathlib import Path

from src.book_names import resolve_book_names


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


if __name__ == '__main__':
    unittest.main()
