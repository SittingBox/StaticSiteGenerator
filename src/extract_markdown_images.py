import re

def extract_markdown_images(text):
    # This function extracts markdown images from a given text and returns a list of TextNodes with type IMAGE
    # Markdown image syntax: ![alt text](image url)
    pattern = r'!\[(.*?)\]\((.*?)\)'
    matches = re.findall(pattern, text)
    image_nodes = []
    for match in matches:
        alt_text = match[0]
        image_url = match[1]
        image_nodes.append((alt_text, image_url))
    return image_nodes