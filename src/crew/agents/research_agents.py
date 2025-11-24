from crewai import Agent, LLM
from ..tools.search_tools import EXASearchTool, WebScrapingTool
from ..tools.analysis_tools import DataAnalysisTool, SentimentAnalysisTool
import os

def create_llm():
    """Create standardized LLM configuration for all agents."""
    return LLM(
        api_key=os.environ.get("GROQ_API_KEY"),
        model="groq/llama-3.3-70b-versatile"
    )

class ResearchAgents:
    """Factory class for creating specialized research agents."""
    
    @staticmethod
    def data_collector():
        """Agent specialized in gathering raw data and information."""
        return Agent(
            role='Data Collection Specialist',
            goal='Gather comprehensive and accurate data from multiple sources',
            backstory="""You are an expert data collector with years of experience in 
            information gathering. You excel at finding relevant, up-to-date information 
            from various sources and ensuring data quality and reliability.""",
            tools=[EXASearchTool(), WebScrapingTool()],
            llm=create_llm(),
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=True
        )
    
    @staticmethod
    def research_analyst():
        """Agent specialized in analyzing and synthesizing research data."""
        return Agent(
            role='Research Analyst',
            goal='Analyze collected data and extract meaningful insights',
            backstory="""You are a seasoned research analyst with expertise in data 
            interpretation, trend analysis, and insight generation. You excel at 
            identifying patterns, correlations, and key findings from complex datasets.""",
            tools=[DataAnalysisTool(), SentimentAnalysisTool()],
            llm=create_llm(),
            verbose=True,
            allow_delegation=False,
            max_iter=4,
            memory=True
        )
    
    @staticmethod
    def content_strategist():
        """Agent specialized in content creation and strategic recommendations."""
        return Agent(
            role='Content Strategy Expert',
            goal='Transform research insights into actionable strategic recommendations',
            backstory="""You are a strategic content expert with deep understanding of 
            market dynamics and business strategy. You specialize in translating complex 
            research findings into clear, actionable recommendations for stakeholders.""",
            tools=[],
            llm=create_llm(),
            verbose=True,
            allow_delegation=False,
            max_iter=3,
            memory=True
        )
    
    @staticmethod
    def quality_reviewer():
        """Agent specialized in quality assurance and fact-checking."""
        return Agent(
            role='Quality Assurance Specialist',
            goal='Ensure accuracy, completeness, and quality of research outputs',
            backstory="""You are a meticulous quality assurance expert with a keen eye 
            for detail. You specialize in fact-checking, validating sources, and ensuring 
            research outputs meet the highest standards of accuracy and completeness.""",
            tools=[EXASearchTool()],
            llm=create_llm(),
            verbose=True,
            allow_delegation=False,
            max_iter=2,
            memory=True
        )