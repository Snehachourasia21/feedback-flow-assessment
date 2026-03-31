import structlog
from typing import Tuple

logger = structlog.get_logger()

# Our "Mock AI" logic that categorizes purely based on keywords to keep the assignment simple.
def analyze_feedback(text: str) -> Tuple[str, str]:
    """
    Simulates an LLM call to categorize and assess sentiment.
    Returns (category, sentiment)
    """
    logger.info("analyzing_feedback", text_length=len(text))
    
    text_lower = text.lower()
    
    # Simple rule-based mock AI for categorization
    if any(word in text_lower for word in ["bug", "fail", "broken", "error", "crash"]):
        category = "Bug Report"
        sentiment = "Negative"
    elif any(word in text_lower for word in ["wish", "feature", "add", "could", "would be nice"]):
        category = "Feature Request"
        sentiment = "Neutral"
    elif any(word in text_lower for word in ["love", "great", "awesome", "perfect", "good", "amazing"]):
        category = "Praise"
        sentiment = "Positive"
    else:
        category = "General Feedback"
        sentiment = "Neutral"
        
    logger.info("analysis_complete", category=category, sentiment=sentiment)
    return category, sentiment
