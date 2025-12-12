"""
KFF.org Chatbot - A citation-based chatbot using only KFF.org sources
"""

from .chatbot import KFFChatbot
from .kff_searcher import KFFSearcher
from .citation_manager import CitationManager, Citation, SourcedStatement

__version__ = "1.0.0"
__all__ = ["KFFChatbot", "KFFSearcher", "CitationManager", "Citation", "SourcedStatement"]
