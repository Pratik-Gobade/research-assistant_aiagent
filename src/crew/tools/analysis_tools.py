from typing import Type, List, Dict, Any
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
import re
import json
from collections import Counter
from datetime import datetime

class DataAnalysisToolSchema(BaseModel):
    data: str = Field(..., description="Raw data or text to analyze")
    analysis_type: str = Field(default="comprehensive", description="Type of analysis: trends, statistics, or comprehensive")

class DataAnalysisTool(BaseTool):
    name: str = "Data Analysis Engine"
    description: str = "Analyze data for trends, patterns, and statistical insights"
    args_schema: Type[BaseModel] = DataAnalysisToolSchema
    
    def _run(self, data: str, analysis_type: str = "comprehensive"):
        """Perform comprehensive data analysis."""
        try:
            analysis_results = {
                "analysis_type": analysis_type,
                "timestamp": datetime.now().isoformat(),
                "data_length": len(data),
                "insights": {}
            }
            
            # Extract numbers and statistics
            numbers = re.findall(r'\b\d+(?:\.\d+)?(?:%|\s*percent|\s*billion|\s*million|\s*thousand)?\b', data.lower())
            analysis_results["insights"]["numerical_data"] = {
                "count": len(numbers),
                "values": numbers[:10] if numbers else []
            }
            
            # Extract dates and time references
            date_patterns = [
                r'\b\d{4}\b',  # Years
                r'\b(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{4}\b',
                r'\b\d{1,2}/\d{1,2}/\d{4}\b',
                r'\b\d{1,2}-\d{1,2}-\d{4}\b'
            ]
            
            dates_found = []
            for pattern in date_patterns:
                dates_found.extend(re.findall(pattern, data.lower()))
            
            analysis_results["insights"]["temporal_data"] = {
                "dates_found": len(dates_found),
                "recent_years": [d for d in dates_found if '2024' in d or '2025' in d]
            }
            
            # Keyword frequency analysis
            words = re.findall(r'\b[a-zA-Z]{4,}\b', data.lower())
            word_freq = Counter(words)
            top_keywords = word_freq.most_common(15)
            
            analysis_results["insights"]["keyword_analysis"] = {
                "total_words": len(words),
                "unique_words": len(word_freq),
                "top_keywords": top_keywords
            }
            
            # Sentiment indicators
            positive_words = ['growth', 'increase', 'positive', 'success', 'opportunity', 'improvement', 'strong', 'rising', 'gain']
            negative_words = ['decline', 'decrease', 'negative', 'loss', 'risk', 'challenge', 'weak', 'falling', 'drop']
            
            positive_count = sum(1 for word in positive_words if word in data.lower())
            negative_count = sum(1 for word in negative_words if word in data.lower())
            
            analysis_results["insights"]["sentiment_indicators"] = {
                "positive_signals": positive_count,
                "negative_signals": negative_count,
                "sentiment_ratio": positive_count / max(negative_count, 1)
            }
            
            # Market and business terms
            business_terms = ['market', 'revenue', 'profit', 'investment', 'strategy', 'competition', 'customer', 'product', 'service']
            business_mentions = {term: data.lower().count(term) for term in business_terms}
            
            analysis_results["insights"]["business_context"] = {
                "business_terms": business_mentions,
                "market_focus": business_mentions.get('market', 0) > 2
            }
            
            return analysis_results
            
        except Exception as e:
            return f"Analysis error: {str(e)}"

class SentimentAnalysisToolSchema(BaseModel):
    text: str = Field(..., description="Text content to analyze for sentiment")
    context: str = Field(default="general", description="Context for sentiment analysis (market, product, general)")

class SentimentAnalysisTool(BaseTool):
    name: str = "Sentiment Analysis Engine"
    description: str = "Analyze sentiment and emotional tone of text content"
    args_schema: Type[BaseModel] = SentimentAnalysisToolSchema
    
    def _run(self, text: str, context: str = "general"):
        """Perform sentiment analysis on text content."""
        try:
            # Define sentiment lexicons
            positive_indicators = {
                'market': ['bullish', 'growth', 'expansion', 'opportunity', 'strong', 'rising', 'positive', 'optimistic', 'confident'],
                'product': ['innovative', 'successful', 'popular', 'effective', 'quality', 'excellent', 'superior', 'breakthrough'],
                'general': ['good', 'great', 'excellent', 'positive', 'success', 'achievement', 'improvement', 'benefit']
            }
            
            negative_indicators = {
                'market': ['bearish', 'decline', 'recession', 'risk', 'volatile', 'falling', 'negative', 'pessimistic', 'uncertain'],
                'product': ['failed', 'poor', 'defective', 'inferior', 'problematic', 'disappointing', 'flawed'],
                'general': ['bad', 'poor', 'negative', 'failure', 'problem', 'issue', 'concern', 'difficulty']
            }
            
            neutral_indicators = ['stable', 'steady', 'consistent', 'maintained', 'unchanged', 'moderate']
            
            text_lower = text.lower()
            
            # Count sentiment indicators
            pos_words = positive_indicators.get(context, positive_indicators['general'])
            neg_words = negative_indicators.get(context, negative_indicators['general'])
            
            positive_count = sum(1 for word in pos_words if word in text_lower)
            negative_count = sum(1 for word in neg_words if word in text_lower)
            neutral_count = sum(1 for word in neutral_indicators if word in text_lower)
            
            total_sentiment_words = positive_count + negative_count + neutral_count
            
            # Calculate sentiment scores
            if total_sentiment_words > 0:
                positive_ratio = positive_count / total_sentiment_words
                negative_ratio = negative_count / total_sentiment_words
                neutral_ratio = neutral_count / total_sentiment_words
            else:
                positive_ratio = negative_ratio = neutral_ratio = 0
            
            # Determine overall sentiment
            if positive_ratio > negative_ratio + 0.1:
                overall_sentiment = "Positive"
            elif negative_ratio > positive_ratio + 0.1:
                overall_sentiment = "Negative"
            else:
                overall_sentiment = "Neutral"
            
            # Confidence score
            confidence = min(total_sentiment_words / 10, 1.0)  # Max confidence at 10+ sentiment words
            
            sentiment_analysis = {
                "context": context,
                "overall_sentiment": overall_sentiment,
                "confidence_score": round(confidence, 2),
                "sentiment_distribution": {
                    "positive": round(positive_ratio, 2),
                    "negative": round(negative_ratio, 2),
                    "neutral": round(neutral_ratio, 2)
                },
                "sentiment_counts": {
                    "positive_words": positive_count,
                    "negative_words": negative_count,
                    "neutral_words": neutral_count,
                    "total_sentiment_words": total_sentiment_words
                },
                "text_length": len(text),
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            return sentiment_analysis
            
        except Exception as e:
            return f"Sentiment analysis error: {str(e)}"