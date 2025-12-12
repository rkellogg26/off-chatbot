"""
Citation management for KFF chatbot.
Tracks sources and ensures every statement is tied to a KFF.org source.
"""

from typing import List, Dict, Set
from dataclasses import dataclass, field


@dataclass
class Citation:
    """Represents a citation to a KFF.org source"""
    source_id: int
    title: str
    url: str
    date: str
    relevant_excerpt: str = ""


@dataclass
class SourcedStatement:
    """A statement with its supporting citations"""
    statement: str
    citations: List[Citation] = field(default_factory=list)

    def add_citation(self, citation: Citation):
        """Add a citation to this statement"""
        self.citations.append(citation)

    def get_citation_markers(self) -> str:
        """Get citation markers for this statement (e.g., [1][2])"""
        if not self.citations:
            return ""
        markers = "".join([f"[{c.source_id}]" for c in self.citations])
        return f" {markers}"

    def get_formatted_statement(self) -> str:
        """Get the statement with citation markers"""
        return f"{self.statement}{self.get_citation_markers()}"


class CitationManager:
    """Manages citations and sources for the chatbot"""

    def __init__(self):
        self.sources: Dict[int, Citation] = {}
        self.next_source_id = 1
        self.used_urls: Set[str] = set()

    def add_source(self, title: str, url: str, date: str, excerpt: str = "") -> int:
        """
        Add a new source and return its ID.

        Args:
            title: Article title
            url: Article URL
            date: Publication date
            excerpt: Relevant excerpt from the article

        Returns:
            Source ID number
        """
        # Check if this URL is already tracked
        for source_id, citation in self.sources.items():
            if citation.url == url:
                return source_id

        source_id = self.next_source_id
        self.sources[source_id] = Citation(
            source_id=source_id,
            title=title,
            url=url,
            date=date,
            relevant_excerpt=excerpt
        )
        self.used_urls.add(url)
        self.next_source_id += 1
        return source_id

    def get_citation(self, source_id: int) -> Citation:
        """Get a citation by its ID"""
        return self.sources.get(source_id)

    def format_sources_list(self) -> str:
        """
        Format all sources as a bibliography.

        Returns:
            Formatted string listing all sources
        """
        if not self.sources:
            return ""

        lines = ["\n\nSources:"]
        for source_id in sorted(self.sources.keys()):
            citation = self.sources[source_id]
            lines.append(f"[{source_id}] {citation.title} ({citation.date})")
            lines.append(f"    {citation.url}")

        return "\n".join(lines)

    def create_statement(self, text: str, source_ids: List[int]) -> SourcedStatement:
        """
        Create a sourced statement with citations.

        Args:
            text: The statement text
            source_ids: List of source IDs that support this statement

        Returns:
            SourcedStatement object
        """
        statement = SourcedStatement(statement=text)
        for source_id in source_ids:
            if source_id in self.sources:
                statement.add_citation(self.sources[source_id])
        return statement

    def has_sources(self) -> bool:
        """Check if any sources have been added"""
        return len(self.sources) > 0

    def clear(self):
        """Clear all sources and reset"""
        self.sources.clear()
        self.used_urls.clear()
        self.next_source_id = 1
