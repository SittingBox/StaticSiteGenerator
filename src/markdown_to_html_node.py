from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import BlockType, block_to_block_type
from htmlnode import ParentNode, HTMLNode
from text_to_textnodes import text_to_textnodes
from text_node_to_html_node import text_node_to_html_node
from textnode import TextNode, TextType

def markdown_to_html_node(markdown):
    # This is a very basic implementation and does not cover all markdown features.
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            html_nodes.append(ParentNode("p", text_to_children(block.replace("\n", " "))))
        elif block_type == BlockType.HEADING:
            level = block.count("#",0,6)
            text = block[level + 1:]
            html_nodes.append(ParentNode(f"h{level}", text_to_children(text)))
        elif block_type == BlockType.CODE:
            code_string = block[4:-3]
            code_node = TextNode(code_string, TextType.TEXT)
            code_html_node = text_node_to_html_node(code_node)
            html_nodes.append(ParentNode("pre",[ParentNode("code", [code_html_node])]))
        elif block_type == BlockType.QUOTE:
            items = [line[1:].strip() for line in block.splitlines()]
            content = " ".join(items)
            html_nodes.append(ParentNode("blockquote", text_to_children(content)))
        elif block_type == BlockType.UNORDERED_LIST:
            items = [line[2:] for line in block.splitlines()]
            html_nodes.append(ParentNode("ul", [ParentNode("li", text_to_children(item)) for item in items]))
        elif block_type == BlockType.ORDERED_LIST:
            items = [line.split(". ", 1)[1].rstrip() for line in block.splitlines()]
            html_nodes.append(ParentNode("ol", [ParentNode("li", text_to_children(item)) for item in items]))
    return ParentNode("div", html_nodes)

def text_to_children(text):
    textnodes = text_to_textnodes(text)
    htmlnodes = []
    for textnode in textnodes:
        htmlnode = text_node_to_html_node(textnode)
        htmlnodes.append(htmlnode)
    return htmlnodes
    