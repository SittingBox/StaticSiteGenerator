from markdown_to_html_node import markdown_to_html_node
from extract_title import extract_title
import os

def generate_page(from_path, template_path, dest_path, base_path):
    print(f"Generating page from {from_path} to {dest_path} using template {template_path}")
    with open(from_path, 'r') as f:
        content = f.read()
    with open(template_path, 'r') as f:
        template = f.read()
    html_content = markdown_to_html_node(content)
    template = template.replace("{{ Title }}", extract_title(content))
    final_html = template.replace("{{ Content }}", html_content.to_html())
    final_html = final_html.replace("href=\"/", f"href=\"{base_path}")
    final_html = final_html.replace("src=\"/", f"src=\"{base_path}")
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, 'w') as f:
        f.write(final_html)

def generate_pages_recursive(content_path, dest_path, basepath):
    if not os.path.exists(dest_path):
        os.mkdir(dest_path)
    for item in os.listdir(content_path):
        item_path = os.path.join(content_path, item)
        if os.path.isdir(item_path):
            generate_pages_recursive(item_path, os.path.join(dest_path, item), basepath)
        elif item.endswith(".md"):
            item = item.replace(".md", ".html")
            generate_page(item_path, "./template.html", os.path.join(dest_path, item), basepath)