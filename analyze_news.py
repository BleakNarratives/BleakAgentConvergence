import argparse
import sys
from skill_agent_convergence.news_analyzer import NewsAnalyzer

def main():
    parser = argparse.ArgumentParser(description="Analyze news for fakeness.")
    parser.add_argument("text", type=str, help="The news text to analyze.")
    args = parser.parse_args()
    
    analyzer = NewsAnalyzer()
    print(f"Result: {analyzer.analyze_single(args.text)}")

if __name__ == "__main__":
    main()
