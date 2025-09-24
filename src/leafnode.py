# src/leafnode.py
from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        # children must always be None for a leaf
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        # All leaf nodes must have a value
        if self.value is None:
            raise ValueError("LeafNode must have a value")

        # Raw text node
        if self.tag is None:
            return self.value

        # Normal HTML element with optional attributes
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

