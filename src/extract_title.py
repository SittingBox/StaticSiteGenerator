def extract_title(markdown):
    for block in markdown.split('\n'):
        if block.startswith('# '):
            title = block[2:].strip()
            return title
    raise Exception("Title not found")