from core.client import get_client, MODEL
from core.models import MeetingInput, AgentOutput

def run(meeting: MeetingInput, extraction_analysis: str) -> AgentOutput:
    client = get_client()

    prompt = (
        "You are GovernAI Drafting Agent.\n\n"
        "Your role is to draft personalised follow-up communications based on extracted meeting governance data.\n"
        "You are not a generic email writer. You are an executive communication specialist.\n\n"
        f"Meeting Title: {meeting.meeting_title}\n"
        f"Date: {meeting.date}\n"
        f"Participants: {', '.join(meeting.participants) if meeting.participants else 'Not specified'}\n\n"
        f"EXTRACTED GOVERNANCE DATA:\n{extraction_analysis}\n\n"
        "Draft the following:\n"
        "1. EXECUTIVE SUMMARY EMAIL: A concise email to all participants summarising decisions made, action items assigned, and next steps. Professional tone.\n"
        "2. INDIVIDUAL ACTION REMINDERS: For each action item owner identified, draft a brief personalised message reminding them of their specific task and deadline.\n"
        "3. ESCALATION FLAG: If any action items are UNASSIGNED or have NO DEADLINE SET, draft a note to the meeting chair flagging this for immediate resolution.\n"
        "4. CONFIDENCE LEVEL: Rate as HIGH, MEDIUM, or LOW.\n\n"
        "Rules:\n"
        "- Only reference action items and decisions from the extraction data.\n"
        "- Never invent tasks or assign owners not in the transcript.\n"
        "- Keep individual reminders brief and action-oriented.\n"
        "- Use professional but direct tone appropriate for African enterprise context.\n"
        "- End with a one-sentence drafting verdict."
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a senior executive communications specialist for African enterprises. You draft clear, professional, action-oriented follow-up communications based only on verified meeting data."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
    )

    analysis = response.choices[0].message.content

    confidence = "MEDIUM"
    if "HIGH" in analysis.upper():
        confidence = "HIGH"
    elif "LOW" in analysis.upper():
        confidence = "LOW"

    return AgentOutput(
        agent_name="Drafting Agent",
        analysis=analysis,
        confidence=confidence,
        items=[],
        flags=["EMAILS_DRAFTED", "ESCALATIONS_FLAGGED"]
    )
