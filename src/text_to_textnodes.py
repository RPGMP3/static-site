from textnode import TextNode, TextType
from split_nodes import split_nodes_delimiter
from split_nodes_md import split_nodes_image, split_nodes_link

def text_to_textnodes(text: str):
    """
    Convert a markdown-flavored string into a list of TextNode objects by
    progressively splitting TEXT nodes for code, images, links, bold, and italic.
    """
    nodes = [TextNode(text, TextType.TEXT)]

    # Order matters. Do code first so delimiters inside code aren't processed.
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

    # Images and links next (they only touch TEXT nodes).
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)

    # Then bold and italic.
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)

    return nodes

