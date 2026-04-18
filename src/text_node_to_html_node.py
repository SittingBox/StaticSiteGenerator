from htmlnode import LeafNode
from textnode import TextType

def text_node_to_html_node(text_node):
        if text_node.text_type not in TextType:
            raise Exception("Invalid text type")
        if text_node.text_type == TextType.TEXT:
            return LeafNode(tag=None, value=text_node.text)
        elif text_node.text_type == TextType.BOLD:
            return LeafNode(tag=text_node.text_type.value, value=text_node.text)
        elif text_node.text_type == TextType.ITALIC:
            return LeafNode(tag=text_node.text_type.value, value=text_node.text)
        elif text_node.text_type == TextType.CODE:
            return LeafNode(tag=text_node.text_type.value, value=text_node.text)
        elif text_node.text_type == TextType.LINK:
            return LeafNode(tag=text_node.text_type.value, value=text_node.text, props={"href": text_node.url})
        elif text_node.text_type == TextType.IMAGE:
            return LeafNode(tag=text_node.text_type.value, value="", props={"src": text_node.url, "alt": text_node.text})
