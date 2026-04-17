from textnode import TextNode, TextType
from extract_markdown_images import extract_markdown_images

def split_nodes_image(old_nodes):
    return_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            return_list.append(node)
            continue
        image_text = extract_markdown_images(node.text)
        if image_text == []:
            return_list.append(node)
            continue
        text_to_split = node.text
        for i in range(len(image_text)):
            alt_text, image_url = image_text[i]
            split_text = text_to_split.split(f"![{alt_text}]({image_url})", maxsplit=1)
            if len(split_text) == 1:
                return_list.append(node)
                continue
            if split_text[0] != "":
                return_list.append(TextNode(split_text[0], TextType.TEXT))
            if len(split_text) > 1:
                return_list.append(TextNode(alt_text, TextType.IMAGE, image_url))
                text_to_split = split_text[1]
        if text_to_split != "":
            return_list.append(TextNode(text_to_split, TextType.TEXT))
    return return_list