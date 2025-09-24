import unittest
from block_types import BlockType, block_to_block_type

class TestBlockTypes(unittest.TestCase):
    def test_heading_levels(self):
        self.assertEqual(block_to_block_type("# Title"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Small"), BlockType.HEADING)

    def test_heading_needs_space(self):
        # "#Title" (no space) is not a valid heading → paragraph
        self.assertEqual(block_to_block_type("#Title"), BlockType.PARAGRAPH)

    def test_code_block(self):
        code = "```\nprint('hi')\n```"
        self.assertEqual(block_to_block_type(code), BlockType.CODE)

    def test_quote_block(self):
        quote = "> line one\n> line two"
        self.assertEqual(block_to_block_type(quote), BlockType.QUOTE)

    def test_unordered_list(self):
        ul = "- item one\n- item two\n- item three"
        self.assertEqual(block_to_block_type(ul), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        ol = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(ol), BlockType.ORDERED_LIST)

    def test_ordered_list_requires_increment(self):
        bad = "1. first\n3. third"
        self.assertEqual(block_to_block_type(bad), BlockType.PARAGRAPH)

    def test_paragraph_default(self):
        p = "This is a paragraph with **bold** and _italic_."
        self.assertEqual(block_to_block_type(p), BlockType.PARAGRAPH)

    def test_empty_is_paragraph(self):
        self.assertEqual(block_to_block_type(""), BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()

