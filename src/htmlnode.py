# src/htmlnode.py

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        """
        tag: str | None
        value: str | None
        children: list[HTMLNode] | None
        props: dict[str, str] | None
        """
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        """Subclasses will implement actual HTML rendering."""
        raise NotImplementedError("Subclasses must implement to_html()")

    def props_to_html(self) -> str:
        """
        Return a string of HTML attributes with a leading space before each,
        e.g. ' href="https://..." target="_blank"'.
        If no props, return an empty string.
        """
        if not self.props:
            return ""
        # Sort keys for deterministic output in tests
        return "".join(f' {k}="{self.props[k]}"' for k in sorted(self.props))

    def __repr__(self) -> str:
        return (
            f"HTMLNode(tag={self.tag!r}, value={self.value!r}, "
            f"children={self.children!r}, props={self.props!r})"
        )

