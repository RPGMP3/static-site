import unittest
from markdown_blocks import markdown_to_blocks

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_extra_blank_lines(self):
        md = "First\n\n\n\nSecond"
        self.assertEqual(markdown_to_blocks(md), ["First", "Second"])

    def test_leading_and_trailing_space(self):
        md = "   # Heading   \n\n   paragraph   "
        self.assertEqual(markdown_to_blocks(md), ["# Heading", "paragraph"])

    def test_single_block(self):
        md = "Just one block"
        self.assertEqual(markdown_to_blocks(md), ["Just one block"])

if __name__ == "__main__":
    unittest.main()

