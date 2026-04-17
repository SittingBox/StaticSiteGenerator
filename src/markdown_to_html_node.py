from markdown_to_blocks import markdown_to_blocks
from block_to_block_type import block_to_block_type

def markdown_to_html_node(markdown):
    # This is a very basic implementation and does not cover all markdown features.
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        
        # Process each block based on its type
        pass
    return html_nodes