"""
KFF.org Chatbot - Answers questions using only KFF.org sources.
Every sentence is tied back to a KFF.org news source.
"""

import os
from typing import List, Optional
from kff_searcher import KFFSearcher
from citation_manager import CitationManager, SourcedStatement


class KFFChatbot:
    """
    Chatbot that uses only KFF.org content to answer questions.
    Ensures every statement is backed by citations.
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the KFF chatbot.

        Args:
            api_key: Anthropic API key for Claude (uses ANTHROPIC_API_KEY env var if not provided)
        """
        self.searcher = KFFSearcher()
        self.citation_manager = CitationManager()

        # Import anthropic here to allow installation check
        try:
            import anthropic
            self.anthropic = anthropic
        except ImportError:
            raise ImportError(
                "The anthropic package is required. Install it with: pip install anthropic"
            )

        # Set up API key
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "Anthropic API key required. Set ANTHROPIC_API_KEY environment variable "
                "or pass api_key parameter."
            )

        self.client = self.anthropic.Anthropic(api_key=self.api_key)

    def search_kff_sources(self, query: str, num_sources: int = 5, specific_urls: List[str] = None) -> List[dict]:
        """
        Search KFF.org for relevant articles.

        Args:
            query: User's question or search query
            num_sources: Number of sources to retrieve
            specific_urls: Optional list of specific KFF.org URLs to fetch

        Returns:
            List of article data dictionaries
        """
        articles = []

        # If specific URLs provided, fetch those first
        if specific_urls:
            for url in specific_urls:
                if 'kff.org' in url:
                    print(f"  Fetching specific URL: {url}")
                    article = self.searcher.fetch_article_content(url)
                    if article and article['content']:
                        articles.append(article)

        # If we don't have enough articles, search for more
        if len(articles) < num_sources:
            print(f"Searching KFF.org for: {query}")
            search_results = self.searcher.search(query, max_results=num_sources - len(articles))

            for result in search_results:
                print(f"  Fetching: {result['title']}")
                article = self.searcher.fetch_article_content(result['url'])
                if article and article['content']:
                    articles.append(article)

        return articles

    def answer_question(self, question: str, num_sources: int = 5) -> str:
        """
        Answer a question using only KFF.org sources.

        Args:
            question: User's question
            num_sources: Number of KFF sources to search

        Returns:
            Answer with citations
        """
        # Reset citation manager for new question
        self.citation_manager.clear()

        # Search and fetch KFF.org articles
        articles = self.search_kff_sources(question, num_sources)

        if not articles:
            return "I couldn't find any relevant information on KFF.org to answer your question. Please try rephrasing or asking about a different topic related to health policy and data."

        # Add articles as sources
        source_context = []
        for article in articles:
            source_id = self.citation_manager.add_source(
                title=article['title'],
                url=article['url'],
                date=article['date'],
                excerpt=article['content'][:500]  # Store excerpt for reference
            )
            source_context.append(f"[Source {source_id}] {article['title']} ({article['date']})\n{article['content']}\n")

        # Create prompt for Claude
        context_text = "\n\n".join(source_context)

        prompt = f"""You are a chatbot that ONLY uses information from KFF.org (Kaiser Family Foundation) to answer questions.

CRITICAL REQUIREMENTS:
1. Every single sentence in your response MUST be directly supported by the provided KFF.org sources
2. After each sentence, add citation markers like [1] or [1][2] to indicate which source(s) support that statement
3. DO NOT include any information, statistics, or claims that are not explicitly stated in the provided sources
4. If the sources don't contain enough information to fully answer the question, acknowledge what you can and cannot answer based on the available sources
5. Be factual and precise - only state what the sources explicitly say

Available KFF.org sources:
{context_text}

User's question: {question}

Please provide a well-structured answer using ONLY the information from the sources above. Remember to cite every sentence with [source_id] markers."""

        # Call Claude API
        try:
            message = self.client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=2048,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            answer = message.content[0].text

            # Add sources list at the end
            sources_list = self.citation_manager.format_sources_list()
            full_response = f"{answer}{sources_list}"

            return full_response

        except Exception as e:
            return f"Error generating response: {e}"

    def chat(self, message: str) -> str:
        """
        Process a chat message and return a response.

        Args:
            message: User's message/question

        Returns:
            Chatbot's response with citations
        """
        return self.answer_question(message)
