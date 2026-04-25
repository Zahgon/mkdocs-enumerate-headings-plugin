import re
import logging
from bs4 import BeautifulSoup

from mkdocs_enumerate_headings_plugin.heading import Heading


class HTMLPage:
    def __init__(self, content: str) -> None:

        self.soup = BeautifulSoup(content, "html.parser")
        self.headings = self._find_headings()
        self._find_section_numbering()

    def __str__(self):
        return str(self.soup)

    def enumerate_headings(self, add_span_element: bool = True, start_level: int = 1):
        """
        Adds section numbering to all headings in all pages.

        Args:
            add_span_element (bool): Wrap numbering with <span class='enumerate-heading-plugin'></span>. Defaults to True.
            start_level (int): Do not enumerate headings shallower than this (1-6). Default 1.
        """
        pass

    def enumerate_toc(self, depth: int = 0, start_level: int = 1):
        pass

    def set_page_chapter(self, chapter: int) -> None:
        pass

    def validate(self, page, plugin_config):

        # If no headings, then also valid
        pass

    def _find_headings(self):
        """
        Returns:
            List[Heading]: list of Heading class instances
        """
        pass

    def _find_section_numbering(self):
        """
        This function contains the core algorithm for determining
        the section numbering for each heading.
        
        The main trick is that we look for each heading depth separately
        at the list of lines with headings.
        """
        pass
