"""Markdown extension: add "Page generated on: <date>" at the bottom of every page.

A tree processor adds the footer once, to the whole page. A postprocessor would also add it to
every heading of the table of contents: the toc extension runs the postprocessors on heading names.
"""

import xml.etree.ElementTree as etree
from datetime import datetime, timezone

from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor


class GeneratedDateTreeprocessor(Treeprocessor):
    def run(self, root):
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        etree.SubElement(root, "hr")
        paragraph = etree.SubElement(root, "p")
        small = etree.SubElement(paragraph, "small")
        emphasis = etree.SubElement(small, "em")
        emphasis.text = f"Page generated on: {now}"


class GeneratedDateExtension(Extension):
    def extendMarkdown(self, md):  # noqa: N802 (Markdown API)
        # priority below the toc tree processor (5): the footer is not part of the table of contents
        md.treeprocessors.register(GeneratedDateTreeprocessor(md), "generated_date", 4)


def makeExtension(**kwargs):  # noqa: N802 (Markdown API)
    return GeneratedDateExtension(**kwargs)
