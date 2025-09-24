# src/markdown_to_html.py
from block_types import BlockType, block_to_block_type
from markdown_blocks import markdown_to_blocks
from parentnode import ParentNode
from leafnode import LeafNode
from text_to_textnodes import text_to_textnodes
from textnode_to_html import text_node_to_html_node

def markdown_to_html_node(markdown: str) -> ParentNode:
    """
    Convert a full markdown document to a single <div> ParentNode
    whose children are the block-level HTML nodes.
    """
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        btype = block_to_block_type(block)
        if btype == BlockType.PARAGRAPH:
            children.append(_paragraph_block_to_node(block))
        elif btype == BlockType.HEADING:
            children.append(_heading_block_to_node(block))
        elif btype == BlockType.CODE:
            children.append(_code_block_to_node(block))
        elif btype == BlockType.QUOTE:
            children.append(_quote_block_to_node(block))
        elif btype == BlockType.UNORDERED_LIST:
            children.append(_unordered_list_block_to_node(block))
        elif btype == BlockType.ORDERED_LIST:
            children.append(_ordered_list_block_to_node(block))
        else:
            # Fallback to paragraph
            children.append(_paragraph_block_to_node(block))
    return ParentNode("div", children)

# ---------- helpers ----------

def _text_to_children(text: str):
    """Inline-parse a text string into a list of HTML leaf nodes."""
    tn_list = text_to_textnodes(text)
    return [text_node_to_html_node(tn) for tn in tn_list]

def _paragraph_block_to_node(block: str) -> ParentNode:
    # Join paragraph lines with spaces
    text = " ".join(block.split("\n"))
    return ParentNode("p", _text_to_children(text))

def _heading_block_to_node(block: str) -> ParentNode:
    # Count leading '#' up to 6, then a space
    i = 0
    while i < len(block) and i < 6 and block[i] == "#":
        i += 1
    # strip one space after hashes if present
    text = block[i + 1 :] if i < len(block) and block[i] == " " else block[i:]
    return ParentNode(f"h{i}", _text_to_children(text))

def _code_block_to_node(block: str) -> ParentNode:
    # Fenced code: starts and ends with ```
    inner = block[3:-3]
    if inner.startswith("\n"):
        inner = inner[1:]
    code_leaf = LeafNode("code", inner)  # inline parsing disabled inside code
    return ParentNode("pre", [code_leaf])

def _quote_block_to_node(block: str) -> ParentNode:
    # Each line starts with '>' optionally followed by a space.
    lines = block.split("\n")
    stripped_lines = [l[1:].lstrip() for l in lines]
    text = "\n".join(stripped_lines)
    return ParentNode("blockquote", _text_to_children(text))

def _unordered_list_block_to_node(block: str) -> ParentNode:
    items = []
    for line in block.split("\n"):
        content = line[2:]  # after "- "
        items.append(ParentNode("li", _text_to_children(content)))
    return ParentNode("ul", items)

def _ordered_list_block_to_node(block: str) -> ParentNode:
    items = []
    for idx, line in enumerate(block.split("\n"), start=1):
        prefix = f"{idx}. "
        content = line[len(prefix):] if line.startswith(prefix) else line
        items.append(ParentNode("li", _text_to_children(content)))
    return ParentNode("ol", items)

def markdown_to_html(md: str) -> str:
    """
    Public API expected by tests: return a STRING of HTML.
    We render the <div> children only (no outer <div> wrapper),
    so tests like "<h1>..</h1><p>..</p>" match exactly.
    """
    root = markdown_to_html_node(md)   # ParentNode("div", [...])
    return "".join(child.to_html() for child in root.children)

