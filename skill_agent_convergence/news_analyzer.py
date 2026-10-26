# Note: Re-exported from scripts/detect_fake.py
from scripts.detect_fake import FakeNewsDetector

class NewsAnalyzer:
    def __init__(self):
        self.detector = FakeNewsDetector()
    
    def analyze_stream(self, text_stream):
        """Analyzes a stream or list of texts."""
        results = []
        for text in text_stream:
            results.append({"text": text, "label": self.detector.predict(text)})
        return results

    def analyze_single(self, text):
        return self.detector.predict(text)
