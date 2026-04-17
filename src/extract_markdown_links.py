import re

def extract_markdown_links(text):
    # This function extracts markdown links from a given text and returns a list of TextNodes with type LINK
    # Markdown link syntax: [link text](url)
    pattern = r'\[(.*?)\]\((.*?)\)'
    matches = re.findall(pattern, text)
    link_nodes = []
    for match in matches:
        link_text = match[0]
        link_url = match[1]
        link_nodes.append((link_text, link_url))
    return link_nodes