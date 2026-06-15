#!/usr/bin/env python3
"""Unit tests for citation_enhancer.py"""
import sys
import os
import unittest

script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

from citation_enhancer import extract_paragraphs, detect_unsupported_claims, identify_statistic_opportunities


class TestCitationEnhancer(unittest.TestCase):

    def test_extract_paragraphs_simple(self):
        html = "<p>This is a paragraph with enough words to be considered meaningful. It has more than twenty characters.</p>"
        paras = extract_paragraphs(html)
        self.assertEqual(len(paras), 1)
        self.assertIn('text', paras[0])
        self.assertIn('evidence_score', paras[0])

    def test_detect_unsupported_claims(self):
        paragraphs = [
            {
                'index': 1,
                'text': 'This is the best product ever. Everyone should buy it.',
                'word_count': 10,
                'evidence_score': 0
            }
        ]
        claims = detect_unsupported_claims(paragraphs)
        self.assertEqual(len(claims), 1)
        self.assertEqual(claims[0]['paragraph'], 1)

    def test_identify_statistic_opportunities_no_numbers(self):
        paragraphs = [
            {
                'index': 1,
                'text': 'Many users find our service helpful for increasing productivity.',
                'word_count': 12,
                'has_numbers': False
            }
        ]
        opps = identify_statistic_opportunities(paragraphs)
        self.assertEqual(len(opps), 1)  # Contains 'increase'


if __name__ == '__main__':
    unittest.main()
