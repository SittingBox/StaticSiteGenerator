def markdown_to_blocks(markdown_text):
    # This function will convert markdown text to a list of blocks
    # For simplicity, we will only handle headings and paragraphs
    blocks = []
    lines = markdown_text.split('\n\n')
    for line in lines:
        line = line.strip()
        if line == '':
            continue
        blocks.append(line)
    return blocks