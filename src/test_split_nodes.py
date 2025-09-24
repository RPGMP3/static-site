import unittest
from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter

class TestSplitNodes(unittest.TestCase):
    def test_split_code_backticks(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        out = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(len(out), 3)
        self.assertEqual(out[0].text, "This is text with a ")
        self.assertEqual(out[0].text_type, TextType.TEXT)
        self.assertEqual(out[1].text, "code block")
        self.assertEqual(out[1].text_type, TextType.CODE)
        self.assertEqual(out[2].text, " word")
        self.assertEqual(out[2].text_type, TextType.TEXT)

    def test_split_bold_double_asterisk(self):
        node = TextNode("a **bolded phrase** b", TextType.TEXT)
        out = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual([n.text for n in out], ["a ", "bolded phrase", " b"])
        self.assertEqual([n.text_type for n in out],
                         [TextType.TEXT, TextType.BOLD, TextType.TEXT])

    def test_split_italic_underscore(self):
        node = TextNode("pre _it_ post", TextType.TEXT)
        out = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual([n.text for n in out], ["pre ", "it", " post"])
        self.assertEqual([n.text_type for n in out],
                         [TextType.TEXT, TextType.ITALIC, TextType.TEXT])

    def test_unmatched_delimiter_raises(self):
        node = TextNode("oops **no close", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_non_text_nodes_pass_through(self):
        existing = TextNode("already bold", TextType.BOLD)
        plain = TextNode("hello **x**", TextType.TEXT)
        out = split_nodes_delimiter([existing, plain], "**", TextType.BOLD)
        # First node unchanged
        self.assertIs(out[0], existing)
        # Second node split
        self.assertEqual([n.text for n in out[1:]], ["hello ", "x"])

    def test_ignores_empty_chunks(self):
        node = TextNode("**bold**", TextType.TEXT)
        out = split_nodes_delimiter([node], "**", TextType.BOLD)
        # Should only produce the bold node, no empty text nodes
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].text, "bold")
        self.assertEqual(out[0].text_type, TextType.BOLD)

if __name__ == "__main__":
    unittest.main()

