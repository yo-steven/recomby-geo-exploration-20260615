#!/usr/bin/env python3
"""Unit tests for analyze_content.py"""
import sys
import os
import unittest

script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

from analyze_content import MetaTagsParser, extract_html_content


class TestAnalyzeContent(unittest.TestCase):

    def test_meta_tags_parser_title(self):
        html = "<html><head><title>Test Title</title></head><body></body></html>"
        parser = MetaTagsParser()
        parser.feed(html)
        self.assertEqual(parser.title, "Test Title")

    def test_meta_tags_parser_og(self):
        html = '<html><head><meta property="og:title" content="OG Title"></head></html>'
        parser = MetaTagsParser()
        parser.feed(html)
        self.assertIn('title', parser.open_graph)
        self.assertEqual(parser.open_graph['title'], 'OG Title')

    def test_extract_html_content_word_count(self):
        html = "<html><body><p>Hello world. This is a test.</p></body></html>"
        result = extract_html_content(html)
        self.assertEqual(result['word_count'], 7)

    def test_extract_html_content_headings(self):
        html = "<h1>H1</h1><h2>H2</h2><h3>H3</h3>"
        result = extract_html_content(html)
        self.assertEqual(result['h1_count'], 1)
        self.assertEqual(result['h2_count'], 1)
        self.assertEqual(result['h3_count'], 1)
        self.assertEqual(result['h1'], ['H1'])

    def test_extract_html_content_has_tldr(self):
        html = "<p>TL;DR: This is a summary.</p>"
        result = extract_html_content(html)
        self.assertTrue(result['has_tldr'])


if __name__ == '__main__':
    unittest.main()
