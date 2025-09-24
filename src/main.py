import os
import sys
import shutil
from pathlib import Path

from markdown_to_html import markdown_to_html_node
from markdown_extract import extract_title


def normalize_basepath(p: str) -> str:
    if not p:
        return "/"
    if not p.startswith("/"):
        p = "/" + p
    if not p.endswith("/"):
        p = p + "/"
    return p


def copy_static(src: str, dst: str):
    if os.path.exists(dst):
        shutil.rmtree(dst)
        print(f"Deleted existing directory: {dst}")
    os.mkdir(dst)

    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)
        if os.path.isfile(src_path):
            shutil.copy(src_path, dst_path)
            print(f"Copied file: {src_path} -> {dst_path}")
        elif os.path.isdir(src_path):
            copy_static(src_path, dst_path)


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        md_content = f.read()
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    content_html = markdown_to_html_node(md_content).to_html()
    title = extract_title(md_content)

    html = (
        template
        .replace("{{ Title }}", title)
        .replace("{{ Content }}", content_html)
    )

    # Adjust absolute-root links to work under GitHub Pages subdir
    html = html.replace('href="/', f'href="{basepath}')
    html = html.replace('src="/',  f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(html)


def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str):
    """
    Recursively walk dir_path_content; for each *.md file, render it
    to the parallel path under dest_dir_path, changing .md -> .html.
    """
    content_root = Path(dir_path_content)
    dest_root = Path(dest_dir_path)

    for entry in content_root.iterdir():
        rel = entry.relative_to(content_root)
        if entry.is_dir():
            generate_pages_recursive(str(entry), template_path, str(dest_root / rel), basepath)
        elif entry.is_file() and entry.suffix.lower() == ".md":
            dest_path = (dest_root / rel).with_suffix(".html")
            generate_page(str(entry), template_path, str(dest_path), basepath)


def main():
    # Base path: default "/" (local dev), or passed via CLI: "/REPO_NAME/"
    basepath = normalize_basepath(sys.argv[1] if len(sys.argv) > 1 else "/")

    # Output dir now "docs" (GitHub Pages default)
    output_dir = "docs"

    # 1) Copy static assets (css/images) to docs/
    copy_static("static", output_dir)

    # 2) Generate ALL pages recursively from content/ using template.html
    generate_pages_recursive("content", "template.html", output_dir, basepath)

    print(f"Site generated successfully at '{output_dir}' with basepath='{basepath}'.")


if __name__ == "__main__":
    main()

