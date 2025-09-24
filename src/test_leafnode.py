# src/test_leafnode.py
import unittest
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link_with_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_raw_text_when_tag_none(self):
        node = LeafNode(None, "just text")
        self.assertEqual(node.to_html(), "just text")

    def test_leaf_raises_when_no_value(self):
        with self.assertRaises(ValueError):
            LeafNode("span", None).to_html()

    def test_leaf_multiple_props_sorted_output(self):
        node = LeafNode("a", "Go", {"target": "_blank", "href": "https://x.y"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://x.y" target="_blank">Go</a>'
        )

if __name__ == "__main__":
    unittest.main()

