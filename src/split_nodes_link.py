from textnode import TextNode, TextType
from extract_markdown_links import extract_markdown_links

def split_nodes_link(old_nodes):
    return_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            return_list.append(node)
            continue
        link_text = extract_markdown_links(node.text)
        text_to_split = node.text
        if link_text == []:
            return_list.append(node)
            continue
        for i in range(len(link_text)):
            alt_text, link_url = link_text[i]
            split_text = text_to_split.split(f"[{alt_text}]({link_url})", maxsplit=1)
            if len(split_text) == 1:
                return_list.append(node)
                continue
            if split_text[0] != "":
                return_list.append(TextNode(split_text[0], TextType.TEXT))
            if len(split_text) > 1:
                return_list.append(TextNode(alt_text, TextType.LINK, link_url))
                text_to_split = split_text[1]
        if text_to_split != "":
            return_list.append(TextNode(text_to_split, TextType.TEXT))
    return return_list