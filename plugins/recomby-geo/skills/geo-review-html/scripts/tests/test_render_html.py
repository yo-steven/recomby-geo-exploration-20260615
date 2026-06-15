#!/usr/bin/env python3
"""Unit tests for render_html.py"""
import sys
import os
import unittest

script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

import render_html as rh


class TestRenderHtml(unittest.TestCase):

    def test_md_to_html_paragraph(self):
        md = "This is a paragraph."
        html = rh.md_to_html(md).strip()
        self.assertEqual(html, "<p>This is a paragraph.</p>")

    def test_md_to_html_bold(self):
        md = "This is **bold** text."
        html = rh.md_to_html(md).strip()
        self.assertIn("<strong>bold</strong>", html)

    def test_md_to_html_link(self):
        md = "[link](http://example.com)"
        html = rh.md_to_html(md).strip()
        self.assertIn('<a href="http://example.com" rel="noopener" target="_blank">link</a>', html)

    def test_md_to_html_unordered_list(self):
        md = "- item1\n- item2"
        html = rh.md_to_html(md).strip()
        self.assertIn("<ul>", html)
        self.assertIn("<li>item1</li>", html)

    def test_md_to_html_ordered_list(self):
        md = "1. first\n2. second"
        html = rh.md_to_html(md).strip()
        self.assertIn("<ol>", html)
        self.assertIn("<li>first</li>", html)

    def test_md_to_html_blockquote(self):
        md = "> quoted text"
        html = rh.md_to_html(md).strip()
        self.assertIn("<blockquote>", html)

    def test_md_to_html_code_block(self):
        md = "```\ncode block\n```"
        html = rh.md_to_html(md).strip()
        self.assertIn("<pre><code>", html)

    def test_md_to_html_heading(self):
        md = "# H1\n## H2"
        html = rh.md_to_html(md).strip()
        self.assertIn("<h1>H1</h1>", html)
        self.assertIn("<h2>H2</h2>", html)

    def test_md_to_html_table(self):
        md = "| a | b |\n|---|---|\n| 1 | 2 |"
        html = rh.md_to_html(md).strip()
        self.assertIn("<table>", html)
        self.assertIn("<th>a</th>", html)

    # parse_brief requires slot_ids, we can test basic structure
    def test_parse_brief_no_slots(self):
        md = "# Section\nThis is a brief."
        sections = rh.parse_brief(md, [])
        self.assertEqual(len(sections), 1)
        self.assertEqual(sections[0]['type'], 'prose')


if __name__ == '__main__':
    unittest.main()
