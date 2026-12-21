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

    def test_no_reader_questions(self):
        for item in list(d.ROOT.rglob('*.md')) + [d.ROOT / 'data/cases.json']:
            self.assertNotRegex(item.read_text(encoding='utf-8'), r'[\u003f\uff1f]', item.name)

    def test_formal_korean(self):
        files = [d.ROOT / 'README.ko.md', *sorted((d.ROOT/'docs/ko').glob('*.md'))]
        for page in files:
            text = page.read_text(encoding='utf-8')
            self.assertNotRegex(text, r'[가-힣]요[.!]|[가-힣]까요|[가-힣]죠[.!]', page.name)
            self.assertRegex(text, r'(니다|시오)\.', page.name)

    def test_bilingual_charts(self):
        for lang in ('en', 'ko'):
            folder = d.ROOT / 'docs' / lang
            text = '\n'.join(p.read_text(encoding='utf-8') for p in folder.glob('*.md'))
            for name in ('decoding', 'cache-latency', 'first-token', 'visible-text', 'editing'):
                self.assertIn(f'assets/{lang}/{name}.svg', text)
                self.assertTrue((d.ROOT / 'assets' / lang / (name+'.svg')).is_file())
