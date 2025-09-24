import unittest
from markdown_extract import extract_markdown_images, extract_markdown_links

class TestMarkdownExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_multiple_images(self):
        text = (
            "![one](https://img.com/1.png) and ![two](https://img.com/2.png)"
        )
        matches = extract_markdown_images(text)
        self.assertEqual(len(matches), 2)
        self.assertEqual(matches[0], ("one", "https://img.com/1.png"))

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://boot.dev)"
        )
        self.assertListEqual([("link", "https://boot.dev")], matches)

    def test_extract_multiple_links(self):
        text = (
            "[first](https://one.com) and [second](https://two.com)"
        )
        matches = extract_markdown_links(text)
        self.assertEqual(len(matches), 2)
        self.assertEqual(matches[1], ("second", "https://two.com"))

    def test_images_not_extracted_as_links(self):
        text = "![img](https://i.imgur.com/a.png)"
        link_matches = extract_markdown_links(text)
        self.assertEqual(link_matches, [])

if __name__ == "__main__":
    unittest.main()

