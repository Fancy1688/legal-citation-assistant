import re
from typing import List, Dict

class CitationParser:
    """
    Parses legal citations in OSCOLA format from South African legal texts
    OSCOLA: Oxford Standard for the Citation of Legal Authorities
    """
    
    def __init__(self):
        # OSCOLA patterns for South African legal citations
        self.patterns = {
            # Acts: e.g., "Constitution of the Republic of South Africa, 1996"
            "act": r'([A-Z][A-Za-z\s]+Act(?:\s+No\.?\s+\d+\s+of\s+\d{4})?)',
            
            # Court cases: e.g., "Smith v Jones (2020) 1 SA 123"
            "case": r'([A-Z][a-z]+\s+v\.?\s+[A-Z][a-z]+\s*\(\d{4}\)\s*\d+\s+SA\s+\d+)',
            
            # Regulations: e.g., "General Data Protection Regulation (2016)"
            "regulation": r'([A-Z][A-Za-z\s]+(?:Regulations?|Rules?)\s*(?:\(\d{4}\))?)',
            
            # Constitution references: e.g., "Section 12 of the Constitution"
            "constitution": r'((?:Schedule|Article|Section|s\.)\s*\d+\s+(?:of\s+)?(?:the\s+)?Constitution)',
            
            # Bill references: e.g., "Bill of Rights"
            "bill": r'(Bill of Rights)',
        }
    
    def parse_citations(self, text: str) -> List[Dict]:
        """
        Extract all legal citations from text
        """
        citations = []
        found_positions = set()
        
        for citation_type, pattern in self.patterns.items():
            for match in re.finditer(pattern, text, re.IGNORECASE):
                start, end = match.span()
                
                # Avoid duplicate overlapping matches
                if any(s <= start < e or s < end <= e for s, e in found_positions):
                    continue
                
                found_positions.add((start, end))
                
                citations.append({
                    'text': match.group(0),
                    'type': citation_type,
                    'start': start,
                    'end': end
                })
        
        # Sort by position in text
        citations.sort(key=lambda x: x['start'])
        return citations