from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    """
    Classify a stripped markdown block into one of the supported BlockType values.
    Assumes `block` has already been stripped of leading/trailing whitespace.
    """
    if not block:
        return BlockType.PARAGRAPH

    # Code fence block: starts and ends with ```
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    # Heading: 1–6 '#' followed by a space and text (single line)
    # e.g. "# Title", "### Heading"
    if _is_heading(block):
        return BlockType.HEADING

    lines = block.split("\n")

    # Quote: every line starts with '>'
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # Unordered list: every line starts with "- " (dash + space)
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # Ordered list: each line starts with "n. " where n starts at 1 and increments
    if _is_ordered_list(lines):
        return BlockType.ORDERED_LIST

    # Otherwise: paragraph
    return BlockType.PARAGRAPH


def _is_heading(block: str) -> bool:
    # Heading must be a single line
    if "\n" in block:
        return False
    # Count leading '#'s
    i = 0
    while i < len(block) and block[i] == "#":
        i += 1
    # Must be between 1 and 6, and followed by a space
    return 1 <= i <= 6 and i < len(block) and block[i] == " "


def _is_ordered_list(lines: list[str]) -> bool:
    for idx, line in enumerate(lines, start=1):
        prefix = f"{idx}. "
        if not line.startswith(prefix):
            return False
    return True

