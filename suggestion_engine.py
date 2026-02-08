import re
from typing import Dict, Optional

class SuggestionEngine:
    """
    Suggests corrections and improvements for legal citations
    Based on OSCOLA formatting standards
    """
    
    def __init__(self):
        self.abbreviations = {
            "Constitution of the Republic of South Africa, 1996": "Constitution",
            "National Credit Act": "NCA",
            "Protection of Personal Information Act": "POPIA",
            "Labour Relations Act": "LRA",
            "Companies Act": "Companies Act",
            "Basic Conditions of Employment Act": "BCEA",
            "Electronic Communications and Transactions Act": "ECT Act",
            "Promotion of Access to Information Act": "PAIA",
        }
    
    def suggest_correct_format(self, citation: Dict) -> Optional[str]:
        """
        Suggest the correct OSCOLA format for a citation
        """
        text = citation.get('text', '').strip()
        citation_type = citation.get('type', 'unknown')
        
        if citation_type == "act":
            return self._suggest_act_format(text)
        elif citation_type == "case":
            return self._suggest_case_format(text)
        
        return None
    
    def _suggest_act_format(self, text: str) -> Optional[str]:
        """
        Suggest proper Act citation format
        OSCOLA: Full name on first mention, abbreviation thereafter
        """
        for full_name, abbr in self.abbreviations.items():
            if full_name.lower() in text.lower():
                return f"First mention: '{full_name}'; Subsequently: '{abbr}'"
        
        # Check if missing "Act No. X of YYYY" format
        if "Act" in text and "of" not in text and not re.search(r'\d{4}', text):
            return "Ensure format includes: Act No. [number] of [year]"
        
        return None
    
    def _suggest_case_format(self, text: str) -> Optional[str]:
        """
        Suggest proper case citation format
        OSCOLA: Party v Party (Year) Volume Reporter Page
        """
        if " v " not in text:
            return "Case citation should use 'v' (versus) between parties"
        
        if not re.search(r'\(\d{4}\)', text):
            return "Case citation should include year in brackets, e.g., (2020)"
        
        if " SA " not in text and " BCLR " not in text:
            return "South African cases should cite law reports: SA, BCLR, etc."
        
        return None