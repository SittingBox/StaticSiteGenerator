import unittest
from htmlnode import HTMLNode, LeafNode

class test_leafnode(unittest.TestCase):
    def test_leafnode(self):
        node = LeafNode("p", "Hello, World!",props={"class": "text"})
        self.assertEqual(node.to_html(), '<p class="text">Hello, World!</p>')

    def test_leafnode_no_tag(self):
        node = LeafNode(None, "Hello, World!", props={"class": "text"})
        self.assertEqual(node.to_html(), "Hello, World!")

    def test_leafnode_to_html(self):
        node = LeafNode("a", "Click me!", props={"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")