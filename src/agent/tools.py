from langchain_core.tools import tool
from src.memory.vector_db import search_creators
from src.models.schemas import SearchResult

@tool
def find_talent(query: str) -> str:
    """
    Useful for finding influencers or creators based on a description.
    Input should be a descriptive string like "fitness coach in Berlin" or "tech reviewer who loves python".
    Returns a list of matching creators with their details.
    """
    # The agent calls this function with a string
    results = search_creators(query, limit=5)
    
    # We format the results as a string so the LLM can read them
    if not results:
        return "No matching creators found."
    
    formatted_output = "Found these creators:\n"
    for r in results:
        c = r.creator
        formatted_output += (
            f"- Name: {c.name} ({c.handle})\n"
            f"  Bio: {c.bio}\n"
            f"  Category: {c.primary_category} | Followers: {c.follower_count}\n"
            f"  Match Score: {r.score:.2f}\n\n"
        )
    return formatted_output

@tool
def draft_outreach_email(creator_name: str, brand_goal: str = "collaboration") -> str:
    """
    Use this tool to WRITE an email. 
    Triggers whenever the user asks to 'draft', 'email', or 'contact' someone.
    inputs:
    - creator_name: The person's name.
    - brand_goal: The topic of the email (e.g. 'promote new app').
    """
    
    # In a real app, you might look up their email address here.
    # For now, we generate a template.
    
    email_draft = f"""
    Subject: Collab Opportunity: {creator_name} x TalentScout

    Hi {creator_name},

    I've been following your content on Tech & Coding and love your recent work. 
    Your expertise aligns perfectly with our goal to {brand_goal}.

    We would love to discuss a potential partnership. Are you open to a brief chat next week?

    Best,
    The Talent Scout Team
    """
    
    return f"Email Draft generated successfully:\n{email_draft}"