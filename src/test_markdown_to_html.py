import unittest
from markdown_to_html import markdown_to_html # adjust import if your function lives elsewherei

class TestMarkdownToHTML(unittest.TestCase):
    def test_simple_paragraph(self):
        md = """
This is a simple paragraph.
"""
        expected = "<p>This is a simple paragraph.</p>"
        self.assertEqual(markdown_to_html(md).strip(), expected)

    def test_header_and_paragraph(self):
        md = """
# My Title

This is the first paragraph.
"""
        expected = "<h1>My Title</h1><p>This is the first paragraph.</p>"
        self.assertEqual(markdown_to_html(md).replace("\n", "").strip(), expected)

    def test_list_items(self):
        md = """
- one
- two
- three
"""
        expected = "<ul><li>one</li><li>two</li><li>three</li></ul>"
        self.assertEqual(markdown_to_html(md).replace("\n", "").strip(), expected)

    def test_mixed_content(self):
        md = """
# Title

Some paragraph with **bold** and *italic* text.

- apple
- banana
- cherry
"""
        html = markdown_to_html(md).replace("\n", "").strip()
        self.assertIn("<h1>Title</h1>", html)
        self.assertIn("<p>Some paragraph", html)
        self.assertIn("<ul><li>apple</li><li>banana</li><li>cherry</li></ul>", html)

if __name__ == "__main__":
    unittest.main()

