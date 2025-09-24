import re

def extract_markdown_images(text):
    """
    Extract markdown image syntax: ![alt](url)
    Returns a list of (alt, url) tuples.
    """
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)


def extract_markdown_links(text):
    """
    Extract markdown link syntax: [text](url)
    Returns a list of (text, url) tuples.
    Uses negative lookbehind (?<!!) to ensure it isn't an image.
    """
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_title(markdown: str) -> str:
    """
    Return the first H1 header's text (line starting with '# ').
    Raise an Exception if no H1 exists.
    """
    for line in markdown.splitlines():
        if line.startswith("# "):
            return line.lstrip("#").strip()
    raise Exception("No h1 header found in markdown")

