import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_HTMLNode(self):
        node = HTMLNode("p", "Hello, World!", props={"class": "text"})
        self.assertEqual(str(node), '''HTMLNode(p, Hello, World!, children: None, {'class': 'text'})''')

    def test_HTMLNode2(self):
        node = HTMLNode("a", "Hello, World!", children=None, props={"href": "https://www.google.com", "target": "_blank"})
        self.assertEqual(str(node), '''HTMLNode(a, Hello, World!, children: None, {'href': 'https://www.google.com', 'target': '_blank'})''')

    def test_HTMLNode3(self):
        node = HTMLNode("div", None, children=[HTMLNode(tag="p", value="Hello, World!", children=None, props={"class": "text"})], props={"class": "container"})
        self.assertEqual(str(node), '''HTMLNode(div, None, children: [HTMLNode(p, Hello, World!, children: None, {'class': 'text'})], {'class': 'container'})''')
