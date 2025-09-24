# src/test_htmlnode.py

from htmlnode import HTMLNode

def test_props_to_html_multiple_attrs():
    node = HTMLNode(
        tag="a",
        value="click",
        props={"href": "https://example.com", "target": "_blank"}
    )
    s = node.props_to_html()
    # Leading spaces before each attribute are important
    assert ' href="https://example.com"' in s
    assert ' target="_blank"' in s
    # No trailing/leading junk beyond intended spaces
    assert s.startswith(" ")
    # Attributes are deterministic (sorted by key)
    assert s == ' href="https://example.com" target="_blank"'

def test_props_to_html_none_or_empty():
    assert HTMLNode(tag="p", value="hello", props=None).props_to_html() == ""
    assert HTMLNode(tag="p", value="hello", props={}).props_to_html() == ""

def test_repr_shows_fields():
    node = HTMLNode(tag="p", value="hi", children=None, props={"class": "lead"})
    r = repr(node)
    assert "HTMLNode(" in r
    assert "tag='p'" in r
    assert "value='hi'" in r
    assert "{'class': 'lead'}" in r

def test_defaults_are_none():
    node = HTMLNode()
    assert node.tag is None
    assert node.value is None
    assert node.children is None
    assert node.props is None

