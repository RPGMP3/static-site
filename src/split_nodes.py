# src/split_nodes.py
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    """
    Given a list of TextNode-like nodes, split any TEXT nodes by a delimiter and
    return a new list with alternating TEXT and `text_type` nodes.

    - Only TextType.TEXT nodes are split.
    - If delimiters are unbalanced (no matching close), raise ValueError.
    - Non-TEXT nodes are passed through unchanged.
    """
    if not isinstance(delimiter, str) or delimiter == "":
        raise ValueError("Delimiter must be a non-empty string")

    new_nodes = []
    for node in old_nodes:
        # Pass through non-text nodes unchanged
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        # No delimiter found → keep as-is
        if len(parts) == 1:
            new_nodes.append(node)
            continue

        # An odd number of delimiters produces an even number of parts → invalid
        # e.g., "hello **bold" -> ["hello ", "bold"] (even => 2)
        if len(parts) % 2 == 0:
            raise ValueError(f"Unmatched delimiter '{delimiter}' in: {node.text!r}")

        # Build new nodes: even indices = plain text, odd = delimited type
        for i, chunk in enumerate(parts):
            if chunk == "":
                # skip empty chunks to avoid zero-length nodes
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(chunk, TextType.TEXT))
            else:
                new_nodes.append(TextNode(chunk, text_type))

    return new_nodes

