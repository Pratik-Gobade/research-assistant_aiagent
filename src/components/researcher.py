from typing import Type
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from exa_py import Exa
import requests
import streamlit as st
import os
import time
import random

# Import the advanced pipeline
try:
    from src.crew.pipelines.research_pipeline import create_research_pipeline
except ImportError:
    # Fallback if advanced pipeline is not available
    def create_research_pipeline():
        return None

#--------------------------------#
#         EXA Answer Tool        #
#--------------------------------#
class EXAAnswerToolSchema(BaseModel):
    query: str = Field(..., description="The question you want to ask Exa.")

class EXAAnswerTool(BaseTool):
    name: str = "Ask Exa a question"
    description: str = "A tool that asks Exa a question and returns the answer."
    args_schema: Type[BaseModel] = EXAAnswerToolSchema
    answer_url: str = "https://api.exa.ai/answer"

    def _run(self, query: str):
        headers = {
            "accept": "application/json",
            "content-type": "application/json",
            "x-api-key": st.secrets["EXA_API_KEY"]
        }
        
        try:
            response = requests.post(
                self.answer_url,
                json={"query": query, "text": True},
                headers=headers,
            )
            response.raise_for_status() 
        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")  # Log the HTTP error
            print(f"Response content: {response.content}")  # Log the response content for more details
            raise
        except Exception as err:
            print(f"Other error occurred: {err}")  # Log any other errors
            raise

        response_data = response.json()
        answer = response_data["answer"]
        citations = response_data.get("citations", [])
        output = f"Answer: {answer}\n\n"
        if citations:
            output += "Citations:\n"
            for citation in citations:
                output += f"- {citation['title']} ({citation['url']})\n"

        return output

#--------------------------------#
#         LLM & Research Agent   #
#--------------------------------#
def create_researcher(selection):
    """Create a research agent with GROQ LLM configuration.
    
    Args:
        selection (dict): Contains provider and model information
    
    Returns:
        Agent: A configured CrewAI agent ready for research tasks
    """
    model = selection["model"]
    
    llm = LLM(
        api_key=os.environ.get("GROQ_API_KEY"),
        model=f"groq/{model}"
    )
    
    
    researcher = Agent(
        role='Research Analyst',
        goal='Conduct thorough research on given topics for the current year 2025',
        backstory='Expert at analyzing and summarizing complex information',
        tools=[EXAAnswerTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False,  # Disable delegation to avoid caching
    )
    return researcher

#--------------------------------#
#         Research Task          #
#--------------------------------#
def create_research_task(researcher, task_description):
    """Create a research task for the agent to execute.
    
    Args:
        researcher (Agent): The research agent that will perform the task
        task_description (str): The research query or topic to investigate
    
    Returns:
        Task: A configured CrewAI task with expected output format
    """
    return Task(
        description=task_description,
        expected_output="""A comprehensive research report for the year 2025. 
        The report must be detailed yet concise, focusing on the most significant and impactful findings.
        
        Format the output in clean markdown (without code block markers or backticks) using the following structure:

        # Executive Summary
        - Brief overview of the research topic (2-3 sentences)
        - Key highlights and main conclusions
        - Significance of the findings

        # Key Findings
        - Major discoveries and developments
        - Market trends and industry impacts
        - Statistical data and metrics (when available)
        - Technological advancements
        - Challenges and opportunities

        # Analysis
        - Detailed examination of each key finding
        - Comparative analysis with previous developments
        - Industry expert opinions and insights
        - Market implications and business impact

        # Future Implications
        - Short-term impacts (next 6-12 months)
        - Long-term projections
        - Potential disruptions and innovations
        - Emerging trends to watch

        # Recommendations
        - Strategic suggestions for stakeholders
        - Action items and next steps
        - Risk mitigation strategies
        - Investment or focus areas

        # Citations
        - List all sources with titles and URLs
        - Include publication dates when available
        - Prioritize recent and authoritative sources
        - Format as: "[Title] (URL) - [Publication Date if available]"

        Note: Ensure all information is current and relevant to 2025. Include specific dates, 
        numbers, and metrics whenever possible to support findings. All claims should be properly 
        cited using the sources discovered during research.
        """,
        agent=researcher,
        output_file="output/research_report.md"
    )

#--------------------------------#
#         Retry Logic            #
#--------------------------------#
def retry_with_backoff(func, max_retries=5, base_delay=2):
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
                        # Extract seconds from error message
                        import re
                        match = re.search(r'try again in ([0-9.]+)s', str(e))
                        if match:
                            wait_time = float(match.group(1)) + random.uniform(1, 3)
                    except:
                        pass
                
                st.info(f"Rate limit hit. Waiting {wait_time:.1f} seconds before retry {attempt + 1}/{max_retries}...")
                time.sleep(wait_time)
            else:
                raise e
    return None

#--------------------------------#
#         Research Crew          #
#--------------------------------#
def run_research(researcher, task):
    """Execute the research task using the configured agent.
    
    Args:
        researcher (Agent): The research agent to perform the task
        task (Task): The research task to execute
    
    Returns:
        str: The research results in markdown format
    """
    crew = Crew(
        agents=[researcher],
        tasks=[task],
        verbose=True,
        process=Process.sequential
    )
    
    def execute_crew():
        return crew.kickoff()
    
    return retry_with_backoff(execute_crew)

def run_advanced_research_pipeline(topic: str):
    """Execute the advanced multi-agent research pipeline.
    
    Args:
        topic (str): The research topic to investigate
    
    Returns:
        str: The comprehensive research results
    """
    try:
        pipeline = create_research_pipeline()
        if pipeline is None:
            raise ImportError("Advanced pipeline not available")
        return pipeline.execute_research(topic)
    except ImportError:
        st.warning("Advanced pipeline not available, using standard research...")
        # Fallback to standard research
        selection = {"provider": "GROQ", "model": "llama-3.3-70b-versatile"}
        researcher = create_researcher(selection)
        task = create_research_task(researcher, topic)
        return run_research(researcher, task)
