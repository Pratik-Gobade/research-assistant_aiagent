"""
CrewAI Research Pipeline

A comprehensive multi-agent research system with specialized agents for:
- Data Collection
- Research Analysis  
- Content Strategy
- Quality Assurance

The pipeline uses a sequential process with memory and planning capabilities
to deliver high-quality research reports.
"""

from .pipelines.research_pipeline import create_research_pipeline, ResearchPipeline
from .agents.research_agents import ResearchAgents
from .tasks.research_tasks import ResearchTasks

__all__ = [
    'create_research_pipeline',
    'ResearchPipeline', 
    'ResearchAgents',
    'ResearchTasks'
]