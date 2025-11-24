from crewai import Task

class ResearchTasks:
    """Factory class for creating research pipeline tasks."""
    
    @staticmethod
    def data_collection_task(agent, topic):
        """Task for initial data collection and source gathering."""
        return Task(
            description=f"""
            Conduct comprehensive data collection on: {topic}
            
            Your responsibilities:
            1. Search for the most recent and relevant information (2024-2025)
            2. Identify key sources, reports, and expert opinions
            3. Gather statistical data, market trends, and industry insights
            4. Collect diverse perspectives from multiple authoritative sources
            5. Ensure information credibility and source reliability
            
            Focus on:
            - Recent developments and news
            - Market data and statistics
            - Expert opinions and analysis
            - Industry reports and whitepapers
            - Academic research and studies
            """,
            expected_output="""
            A comprehensive data collection report containing:
            - List of 15-20 high-quality sources with URLs
            - Key statistics and data points with dates
            - Recent developments and news items
            - Expert quotes and opinions
            - Market trends and industry insights
            - Source credibility assessment
            """,
            agent=agent,
            output_file="output/data_collection.md"
        )
    
    @staticmethod
    def analysis_task(agent, topic):
        """Task for analyzing collected data and extracting insights."""
        return Task(
            description=f"""
            Analyze the collected data on: {topic}
            
            Your responsibilities:
            1. Review all collected data and sources
            2. Identify key patterns, trends, and correlations
            3. Perform sentiment analysis on market opinions
            4. Extract actionable insights and implications
            5. Validate findings against multiple sources
            
            Analysis focus areas:
            - Market trends and trajectory
            - Competitive landscape analysis
            - Risk and opportunity assessment
            - Stakeholder impact analysis
            - Future projections and scenarios
            """,
            expected_output="""
            A detailed analysis report including:
            - Executive summary of key findings
            - Trend analysis with supporting data
            - Market sentiment assessment
            - Risk and opportunity matrix
            - Competitive landscape overview
            - Data-driven insights and implications
            """,
            agent=agent,
            output_file="output/analysis_report.md"
        )
    
    @staticmethod
    def strategy_task(agent, topic):
        """Task for developing strategic recommendations."""
        return Task(
            description=f"""
            Develop strategic recommendations based on research analysis for: {topic}
            
            Your responsibilities:
            1. Review research findings and analysis
            2. Identify strategic opportunities and threats
            3. Develop actionable recommendations
            4. Create implementation roadmap
            5. Assess potential impact and ROI
            
            Strategic focus:
            - Short-term tactical actions (0-6 months)
            - Medium-term strategic initiatives (6-18 months)
            - Long-term vision and positioning (18+ months)
            - Resource allocation recommendations
            - Success metrics and KPIs
            """,
            expected_output="""
            A strategic recommendations report containing:
            - Strategic framework and approach
            - Prioritized action items with timelines
            - Resource requirements and budget considerations
            - Risk mitigation strategies
            - Success metrics and measurement plan
            - Implementation roadmap with milestones
            """,
            agent=agent,
            output_file="output/strategy_report.md"
        )
    
    @staticmethod
    def quality_review_task(agent, topic):
        """Task for quality assurance and final review."""
        return Task(
            description=f"""
            Conduct comprehensive quality review of research outputs for: {topic}
            
            Your responsibilities:
            1. Fact-check all claims and statistics
            2. Verify source credibility and recency
            3. Ensure logical consistency across reports
            4. Validate recommendations against findings
            5. Check for completeness and accuracy
            
            Quality criteria:
            - Factual accuracy and source verification
            - Logical flow and consistency
            - Completeness of analysis
            - Actionability of recommendations
            - Professional presentation standards
            """,
            expected_output="""
            A quality assurance report including:
            - Fact-checking results and corrections
            - Source verification status
            - Consistency assessment
            - Completeness evaluation
            - Final quality score and approval status
            - Recommended improvements (if any)
            """,
            agent=agent,
            output_file="output/quality_review.md"
        )
    
    @staticmethod
    def final_synthesis_task(agent, topic):
        """Task for creating the final comprehensive report."""
        return Task(
            description=f"""
            Create the final comprehensive research report for: {topic}
            
            Synthesize all previous work into a cohesive, professional report that includes:
            1. Executive summary with key insights
            2. Detailed findings and analysis
            3. Strategic recommendations
            4. Implementation guidance
            5. Supporting data and citations
            
            The final report should be publication-ready and suitable for executive presentation.
            """,
            expected_output="""
            A comprehensive final research report in markdown format with:
            
            # Executive Summary
            - Key findings and insights (3-4 bullet points)
            - Strategic implications
            - Critical recommendations
            
            # Research Methodology
            - Data collection approach
            - Analysis framework
            - Quality assurance process
            
            # Key Findings
            - Major discoveries and trends
            - Market dynamics and forces
            - Competitive landscape insights
            - Statistical highlights
            
            # Strategic Analysis
            - Opportunities and threats
            - Market positioning insights
            - Stakeholder impact assessment
            - Future scenario planning
            
            # Recommendations
            - Immediate actions (0-6 months)
            - Strategic initiatives (6-18 months)
            - Long-term positioning (18+ months)
            - Success metrics and KPIs
            
            # Implementation Roadmap
            - Phase-based approach
            - Resource requirements
            - Timeline and milestones
            - Risk mitigation strategies
            
            # Appendices
            - Data sources and methodology
            - Supporting statistics
            - Expert quotes and references
            - Quality assurance results
            
            All sections must include proper citations and be backed by verified data.
            """,
            agent=agent,
            output_file="output/final_research_report.md"
        )