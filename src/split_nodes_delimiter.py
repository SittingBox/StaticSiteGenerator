from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    return_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            return_list.append(node)
            continue
        split_node = node.text.split(delimiter)
        if len(split_node) % 2 == 0:
            raise Exception("Second delimiter not found in text")
        for i in range(len(split_node)):
            if split_node[i] == "":
                continue
            if i % 2 == 0:
                return_list.append(TextNode(split_node[i], TextType.TEXT))
            else:
                return_list.append(TextNode(split_node[i], text_type))
    return return_list
