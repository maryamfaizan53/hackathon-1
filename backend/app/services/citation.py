"""
Citation formatting service to generate "Chapter X, Section Y" references.
Implements citation formatting per FR-BS-005 specification.
"""
from typing import Dict, Any, List
import re


class CitationService:
    """Service class for formatting citations according to FR-BS-005 specification."""

    def __init__(self):
        pass
    
    def format_citation(self, chunk: Dict[str, Any]) -> str:
        """
        Format a citation string for a given chunk according to FR-BS-005.
        Returns "Chapter X, Section Y" format.
        """
        metadata = chunk.get('metadata', {})
        
        # Extract chapter information from metadata
        chapter_number = metadata.get('chapter_number', 'Unknown')
        module = metadata.get('module', 'Unknown Module')
        title = metadata.get('title', 'Unknown Title')
        
        # Try to extract section from the chunk text
        section = self._extract_section(chunk.get('text', ''))
        
        # Format the citation in "Chapter X, Section Y" format per FR-BS-005
        if section:
            return f"Chapter {chapter_number} ({title}), Section {section}"
        else:
            return f"Chapter {chapter_number} ({title})"
    
    def _extract_section(self, text: str) -> str:
        """
        Extract section information from text content.
        Looks for patterns like '# Section', '## Subsection', etc.
        """
        # Look for headings in the text that might indicate sections
        lines = text.split('\n')
        
        for line in lines[:10]:  # Check first 10 lines for headings
            # Look for markdown headings
            if line.startswith('#'):
                # Extract the section title after the heading markers
                heading = line.lstrip('# ')
                # If it's a main section (starts with #), return it
                if line.startswith('# ') or line.startswith('#'):
                    # Try to extract a section number if present
                    section_match = re.search(r'(\d+(?:\.\d+)*)', heading)
                    if section_match:
                        return section_match.group(1)
                    else:
                        # Return the section name if no number is found
                        return heading.split(':')[0].strip()
        
        return ""
    
    def format_multiple_citations(self, chunks: List[Dict[str, Any]]) -> List[str]:
        """
        Format multiple citations from a list of chunks.
        """
        citations = []
        for chunk in chunks:
            citation = self.format_citation(chunk)
            citations.append(citation)
        return citations


# Global instance for convenience
citation_service = CitationService()