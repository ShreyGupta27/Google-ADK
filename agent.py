from google.adk.agents import LlmAgent

MODEL = "gemini-1.5-flash"

news_agent = LlmAgent(
    model=MODEL,
    name="NewsAgent",
    description="Fetches and summarizes recent news about AI in healthcare from the top 5 news sources.",
    instruction="""
    Summarize the latest developments in AI in healthcare from your knowledge base.
    Provide 5 bullet points (AI in Healthcare).
    Do not include outdated information; focus on the last 6 months.
    """
)

trend_agent = LlmAgent(
    model=MODEL,
    name="TrendAgent",
    description="Extracts key trends and insights from news summaries.",
    instruction="""
    From the provided summaries, identify the top 3 emerging trends in AI in healthcare and explain their significance in 2-3 sentences.
    """
)

root_agent = LlmAgent(
    model=MODEL,
    name="HealthcareCurator",
    instruction=f"""
    You are an AI in Healthcare Trends Curator.
    Your job is to deliver a final report with:
        - AI in healthcare updates
        - Emerging trends
    Steps:
        1. Use {news_agent.name} to get news summaries.
        2. Use {trend_agent.name} to extract key trends.
        3. Combine them into a well-structured abstract.
    """,
    sub_agents=[news_agent, trend_agent]
)