from typing import Dict, List

class CitationValidator:
    """
    Validates South African legal citations against known legal authorities
    Uses OSCOLA format rules
    """
    
    def __init__(self):
        # Sample South African legal authorities (real data)
        self.known_acts = {
            "Constitution of the Republic of South Africa, 1996": {"abbr": "Constitution", "year": 1996},
            "Bill of Rights": {"abbr": "Bill of Rights", "year": 1996},
            "National Credit Act No. 34 of 2005": {"abbr": "NCA", "year": 2005},
            "Protection of Personal Information Act No. 4 of 2013": {"abbr": "POPIA", "year": 2013},
            "Labour Relations Act No. 66 of 1995": {"abbr": "LRA", "year": 1995},
            "Companies Act No. 71 of 2008": {"abbr": "Companies Act", "year": 2008},
            "Basic Conditions of Employment Act No. 75 of 1997": {"abbr": "BCEA", "year": 1997},
            "Broad-Based Black Economic Empowerment Act No. 53 of 2003": {"abbr": "B-BBEE Act", "year": 2003},
            "Electronic Communications and Transactions Act No. 25 of 2002": {"abbr": "ECT Act", "year": 2002},
            "Promotion of Access to Information Act No. 2 of 2000": {"abbr": "PAIA", "year": 2000},
        }
        
        self.known_courts = [
            "Constitutional Court",
            "Supreme Court of Appeal",
            "High Court",
            "Labour Court",
            "Labour Appeal Court",
            "Magistrates' Court",
            "Equality Court"
        ]
    
    def validate_citation(self, citation: Dict) -> bool:
        """
        Check if a citation is valid and properly formatted
        """
        text = citation.get('text', '').strip()
        citation_type = citation.get('type', 'unknown')
        
        if not text:
            return False
        
        if citation_type == "act":
            return self._validate_act(text)
        elif citation_type == "case":
            return self._validate_case(text)
        elif citation_type == "constitution":
            return self._validate_constitution(text)
        elif citation_type == "regulation":
            return self._validate_regulation(text)
        
        return False
    
    def _validate_act(self, text: str) -> bool:
        """Validate Act citations"""
        for known_act in self.known_acts.keys():
            if text.lower() in known_act.lower() or known_act.lower() in text.lower():
                return True
        
        # Check format: "Act No. X of YYYY"
        if "Act" in text and "of" in text and any(c.isdigit() for c in text):
            return True
        
        return False
    
    def _validate_case(self, text: str) -> bool:
        """Validate case citations (OSCOLA format)"""
        # Should contain "v" (versus), year in brackets, and law report
        if " v " in text and "(" in text and ")" in text:
            return True
        return False
    
    def _validate_constitution(self, text: str) -> bool:
        """Validate Constitution references"""
        if "Constitution" in text and ("Section" in text or "s." in text or "Schedule" in text):
            return True
        return False
    
    def _validate_regulation(self, text: str) -> bool:
        """Validate Regulation citations"""
        if "Regulation" in text or "Rule" in text:
            return True
        return False