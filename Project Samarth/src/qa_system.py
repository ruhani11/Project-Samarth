"""
qa_system.py  (Rainfall-Only Version)
-------------------------------------
Simple natural-language Q&A layer for rainfall data.
"""

from src.query_engine import QueryEngine

class QASystem:
    def __init__(self, engine: QueryEngine):
        self.engine = engine
        print("[INFO] 🤖 Q&A System ready for rainfall questions.")

    def ask(self, question: str):
        q = question.lower()

        # Compare rainfall between two states
        if "compare" in q and "rainfall" in q:
            if "punjab" in q and "haryana" in q:
                return self.engine.compare_rainfall("Punjab", "Haryana", years=10)
            elif "kerala" in q and "tamil" in q:
                return self.engine.compare_rainfall("Kerala", "Tamil Nadu", years=10)
            else:
                return "⚠️ Please specify two states/subdivisions to compare."

        # Trend for one region
        elif "trend" in q or "over years" in q:
            for sub in ["Punjab", "Kerala", "Tamil Nadu", "Haryana", "Madhya Maharashtra"]:
                if sub.lower() in q:
                    return self.engine.rainfall_trend(sub)
            return "⚠️ Please mention a region/subdivision for trend analysis."

        # Driest years
        elif "driest" in q or "lowest rainfall" in q:
            return self.engine.top_driest_years()

        else:
            return "❓ Sorry, I can only answer rainfall comparison, trend, or driest-year questions for now."
