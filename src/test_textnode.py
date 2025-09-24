import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_different_text(self):
        node = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Goodbye", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_not_eq_different_type(self):
        node = TextNode("Same text", TextType.BOLD)
        node2 = TextNode("Same text", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_eq_url_none_default(self):
        # url defaults to None; nodes equal if text and type match
        node = TextNode("Click", TextType.LINK)
        node2 = TextNode("Click", TextType.LINK, None)
        self.assertEqual(node, node2)

    def test_not_eq_url_differs(self):
        node = TextNode("Click", TextType.LINK, "https://a.example")
        node2 = TextNode("Click", TextType.LINK, "https://b.example")
        self.assertNotEqual(node, node2)

    def test_repr_format(self):
        node = TextNode("Click", TextType.LINK, "https://example.com")
        self.assertEqual(
            repr(node),
            "TextNode('Click', TextType.LINK, 'https://example.com')",
        )


if __name__ == "__main__":
    unittest.main()

