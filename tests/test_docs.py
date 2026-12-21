import unittest
from scripts import check_docs as d


class Guides(unittest.TestCase):
    def test_languages(self):
        self.assertEqual(d.check(), 26)

    def test_missing_chapter(self):
        with self.assertRaises(ValueError):
            d.pair_names({'a', 'b'}, {'a'})

    def test_commands(self):
        with self.assertRaises(ValueError):
            d.parity('```sh\nlms ls\n```', '```sh\nlms ps\n```')

    def test_metrics(self):
        with self.assertRaises(ValueError):
            d.parity('**151.75 tok/s**', '**151.70 tok/s**')

    def test_broken_link(self):
        with self.assertRaises(ValueError):
            d.links(d.ROOT / 'README.md', '[absent](absent.md)')

    def test_traversal(self):
        with self.assertRaises(ValueError):
            d.links(d.ROOT / 'README.md', '[outside](../outside)')
