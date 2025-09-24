import unittest
from textnode import TextNode, TextType
from split_nodes_md import split_nodes_image, split_nodes_link

class TestSplitNodesMD(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images_no_images(self):
        node = TextNode("no images here", TextType.TEXT)
        self.assertEqual(split_nodes_image([node]), [node])

    def test_split_images_preserve_non_text_nodes(self):
        bold = TextNode("already bold", TextType.BOLD)
        txt  = TextNode("![alt](u)", TextType.TEXT)
        out = split_nodes_image([bold, txt])
        self.assertIs(out[0], bold)
        self.assertEqual(out[1].text_type, TextType.IMAGE)
        self.assertEqual(out[1].text, "alt")
        self.assertEqual(out[1].url, "u")

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_split_links_no_links(self):
        node = TextNode("plain text only", TextType.TEXT)
        self.assertEqual(split_nodes_link([node]), [node])

    def test_split_links_preserve_non_text_nodes(self):
        code = TextNode("print(1)", TextType.CODE)
        txt  = TextNode("[a](b)", TextType.TEXT)
        out = split_nodes_link([code, txt])
        self.assertIs(out[0], code)
        self.assertEqual(out[1].text_type, TextType.LINK)
        self.assertEqual(out[1].text, "a")
        self.assertEqual(out[1].url, "b")

    def test_split_links_adjacent(self):
        node = TextNode("[a](u1)[b](u2)", TextType.TEXT)
        out = split_nodes_link([node])
        # No empty text nodes should be produced
        self.assertEqual(
            out,
            [
                TextNode("a", TextType.LINK, "u1"),
                TextNode("b", TextType.LINK, "u2"),
            ],
        )

if __name__ == "__main__":
    unittest.main()

