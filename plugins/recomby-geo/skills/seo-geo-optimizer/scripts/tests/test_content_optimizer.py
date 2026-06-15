#!/usr/bin/env python3
"""Unit tests for content_optimizer.py"""
import sys
import os
import unittest
from html.parser import HTMLParser

# Add parent directory to path to import content_optimizer
script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

import content_optimizer as co


class TestContentOptimizer(unittest.TestCase):

    def test_count_words(self):
        self.assertEqual(co.count_words("Hello world"), 2)
        self.assertEqual(co.count_words(""), 0)
        self.assertEqual(co.count_words("   "), 0)

    def test_optimize_paragraph_length_within_range(self):
        text = "word " * 60
        result = co.optimize_paragraph_length(text, 100, 50)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], text.strip())

    def test_optimize_paragraph_length_too_long(self):
        text = "Word. " * 30  # 60 words, target max 50
        result = co.optimize_paragraph_length(text, 50, 40)
        self.assertGreater(len(result), 1)
        for chunk in result:
            self.assertGreaterEqual(co.count_words(chunk), 40)
            self.assertLessEqual(co.count_words(chunk), 50)

    def test_optimize_sentence_length_short(self):
        text = "Short sentence."
        result = co.optimize_sentence_length(text, 20)
        self.assertEqual(result, text)

    def test_optimize_sentence_length_long(self):
        text = "This is a very long sentence that should be split because it has many words, but it also has a comma which helps."
        result = co.optimize_sentence_length(text, 15)
        sentences = result.split('. ')
        for s in sentences:
            self.assertLessEqual(co.count_words(s.rstrip('.')), 15)

    def test_generate_tldr(self):
        content = {
            'h1': ['Test Topic'],
            'title': 'Test Title',
            'paragraphs': ['This is the first paragraph. It contains important information. We need to summarize it.'] * 5
        }
        tldr = co.generate_tldr(content, 60)
        word_count = co.count_words(tldr)
        self.assertLessEqual(word_count, 60)
        self.assertGreaterEqual(word_count, 20)  # Should not be empty
        self.assertIn('Test Topic', tldr)


if __name__ == '__main__':
    unittest.main()
