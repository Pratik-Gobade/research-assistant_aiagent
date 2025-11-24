from crewai import Crew, Process
from ..agents.research_agents import ResearchAgents
from ..tasks.research_tasks import ResearchTasks
import streamlit as st
import time
import random
import re

class ResearchPipeline:
    """Advanced research pipeline with multiple specialized agents."""
    
    def __init__(self):
        self.agents = self._initialize_agents()
        self.crew = None
        
    def _initialize_agents(self):
        """Initialize all research agents."""
        return {
            'data_collector': ResearchAgents.data_collector(),
            'research_analyst': ResearchAgents.research_analyst(),
            'content_strategist': ResearchAgents.content_strategist(),
            'quality_reviewer': ResearchAgents.quality_reviewer()
        }
    
    def create_research_crew(self, topic: str):
        """Create a crew with all agents and tasks for the research pipeline."""
        
        # Create tasks for each agent
        tasks = [
            ResearchTasks.data_collection_task(
                agent=self.agents['data_collector'],
                topic=topic
            ),
            ResearchTasks.analysis_task(
                agent=self.agents['research_analyst'],
                topic=topic
            ),
            ResearchTasks.strategy_task(
                agent=self.agents['content_strategist'],
                topic=topic
            ),
            ResearchTasks.quality_review_task(
                agent=self.agents['quality_reviewer'],
                topic=topic
            ),
            ResearchTasks.final_synthesis_task(
                agent=self.agents['content_strategist'],  # Content strategist creates final report
                topic=topic
            )
        ]
        
        # Create crew with hierarchical process
        self.crew = Crew(
            agents=list(self.agents.values()),
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
            memory=True,
            planning=True,
            planning_llm=self.agents['research_analyst'].llm
        )
        
        return self.crew
    
    def execute_research(self, topic: str, max_retries: int = 3):
        """Execute the complete research pipeline with retry logic."""
        
        def run_pipeline():
            st.info(f"🚀 Initializing research pipeline for: {topic}")
            crew = self.create_research_crew(topic)
            
            st.info("👥 Research team assembled:")
            st.info("   • Data Collection Specialist - Gathering information")
            st.info("   • Research Analyst - Analyzing data")
            st.info("   • Content Strategist - Developing recommendations")
            st.info("   • Quality Reviewer - Ensuring accuracy")
            
            st.info("🔄 Starting sequential research process...")
            
            result = crew.kickoff()
            return result
        
        return self._retry_with_backoff(run_pipeline, max_retries)
    
    def _retry_with_backoff(self, func, max_retries: int = 3, base_delay: int = 2):
        """Retry function with exponential backoff for rate limiting."""
        for attempt in range(max_retries):
            try:
                return func()
            except Exception as e:
                if "rate_limit" in str(e).lower() or "RateLimitError" in str(e):
                    if attempt == max_retries - 1:
                        raise e
                    
                    # Extract wait time from error message if available
                    wait_time = base_delay * (2 ** attempt) + random.uniform(0, 1)
                    if "try again in" in str(e):
                        try:
                            match = re.search(r'try again in ([0-9.]+)s', str(e))
                            if match:
                                wait_time = float(match.group(1)) + random.uniform(1, 3)
                        except:
                            pass
                    
                    st.warning(f"⏳ Rate limit encountered. Waiting {wait_time:.1f} seconds before retry {attempt + 1}/{max_retries}...")
                    time.sleep(wait_time)
                else:
                    raise e
        return None
    
    def get_pipeline_status(self):
        """Get current status of the research pipeline."""
        if not self.crew:
            return "Pipeline not initialized"
        
        return {
            "agents_count": len(self.agents),
            "agents": list(self.agents.keys()),
            "pipeline_ready": self.crew is not None,
            "process_type": "Sequential with Memory and Planning"
        }

# Factory function for easy import
def create_research_pipeline():
    """Factory function to create a new research pipeline instance."""
    return ResearchPipeline()