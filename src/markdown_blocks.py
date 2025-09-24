def markdown_to_blocks(markdown: str) -> list[str]:
    """
    Split a markdown document string into block strings, separated by blank lines.
    Each block is stripped of leading/trailing whitespace.
    Empty blocks are removed.
    """
    # Split on double newlines (paragraph separators)
    raw_blocks = markdown.split("\n\n")

    blocks = []
    for block in raw_blocks:
        stripped = block.strip()
        if stripped:
            blocks.append(stripped)

    return blocks

