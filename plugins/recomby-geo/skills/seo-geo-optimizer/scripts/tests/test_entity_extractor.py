#!/usr/bin/env python3
"""Unit tests for entity_extractor.py"""
import sys
import os
import unittest

script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if script_dir not in sys.path:
    sys.path.insert(0, script_dir)

from entity_extractor import extract_person_entities, extract_organization_entities, extract_place_entities


class TestEntityExtractor(unittest.TestCase):

    def test_extract_person_with_title(self):
        text = "Dr. John Smith, MD, presented the findings."
        persons = extract_person_entities(text)
        self.assertEqual(len(persons), 1)
        self.assertEqual(persons[0]['name'], 'John Smith')
        self.assertIn('MD', persons[0]['credentials'])

    def test_extract_person_author(self):
        text = "Written by Alice Johnson."
        persons = extract_person_entities(text)
        self.assertEqual(len(persons), 1)
        self.assertEqual(persons[0]['name'], 'Alice Johnson')

    def test_extract_organization(self):
        text = "The research was conducted at Stanford University."
        orgs = extract_organization_entities(text)
        self.assertEqual(len(orgs), 1)
        self.assertIn('Stanford', orgs[0]['name'])

    def test_extract_place(self):
        text = "The clinic is located at 123 Main Street."
        places = extract_place_entities(text)
        self.assertEqual(len(places), 1)
        self.assertIn('123 Main Street', places[0]['name'])


if __name__ == '__main__':
    unittest.main()
