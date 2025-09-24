# src/split_nodes_md.py
from textnode import TextNode, TextType
from markdown_extract import extract_markdown_images, extract_markdown_links

def split_nodes_image(old_nodes):
    """
    For each TextType.TEXT node, split out markdown images:
      ![alt](url)  →  Text(TEXT before) + Text(IMAGE alt, url) + ...
    Non-TEXT nodes are passed through unchanged.
    """
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        imgs = extract_markdown_images(text)

        # No images → keep original as-is
        if not imgs:
            new_nodes.append(node)
            continue

        # Process images left-to-right
        for (alt, url) in imgs:
            marker = f"![{alt}]({url})"
            before, sep, after = text.partition(marker)
            # before
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            # image
            new_nodes.append(TextNode(alt, TextType.IMAGE, url))
            # continue from remainder
            text = after

        # leftover tail
        if text:
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes):
    """
    For each TextType.TEXT node, split out markdown links:
      [text](url)  →  Text(TEXT before) + Text(LINK text, url) + ...
    Non-TEXT nodes are passed through unchanged.
    """
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        links = extract_markdown_links(text)

        # No links → keep original
        if not links:
            new_nodes.append(node)
            continue

        # Process links left-to-right
        for (anchor, url) in links:
            marker = f"[{anchor}]({url})"
            before, sep, after = text.partition(marker)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, url))
            text = after

        if text:
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes

