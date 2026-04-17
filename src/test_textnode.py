import unittest

from textnode import TextNode, TextType
from extract_markdown_images import extract_markdown_images
from split_nodes_image import split_nodes_image


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node = TextNode("This Is MY Test Node.", TextType.ITALIC, "https://www.boot.dev`")
        node2 = TextNode("This Is YOUR Test Node.", TextType.TEXT, "https://www.boot.dev")
        self.assertNotEqual(node, node2)

    def test_not_eq_URL(self):
        node = TextNode("This is a text node", TextType.CODE, "https://www.boot.dev")
        node2 = TextNode("This is a text node", TextType.CODE, "https://www.google.com")
        self.assertNotEqual(node, node2)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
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
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )
    
if __name__ == "__main__":
    unittest.main()