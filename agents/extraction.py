from core.client import get_client, MODEL
from core.models import MeetingInput, AgentOutput

def run(meeting: MeetingInput) -> AgentOutput:
    client = get_client()

    prompt = (
        "You are GovernAI Extraction Agent.\n\n"
        "Your role is to analyze a meeting transcript and extract all governance-critical information.\n"
        "You are not a summarizer. You are a governance intelligence extractor.\n\n"
        f"Meeting Title: {meeting.meeting_title}\n"
        f"Date: {meeting.date}\n"
        f"Participants: {', '.join(meeting.participants) if meeting.participants else 'Not specified'}\n\n"
        f"MEETING TRANSCRIPT:\n{meeting.transcript}\n\n"
        "Extract and structure the following:\n"
        "1. ACTION ITEMS: Every task assigned during the meeting. For each include: task description, owner name, deadline if mentioned.\n"
        "2. DECISIONS MADE: Every formal or informal decision reached during the meeting.\n"
        "3. UNRESOLVED ISSUES: Topics discussed but not resolved that need follow-up.\n"
        "4. KEY RISKS MENTIONED: Any risks, blockers, or concerns raised.\n"
        "5. NEXT MEETING: Any agreed next steps or follow-up meeting dates.\n"
        "6. CONFIDENCE LEVEL: Rate as HIGH, MEDIUM, or LOW based on transcript clarity.\n\n"
        "Rules:\n"
        "- Only extract what is explicitly stated in the transcript.\n"
        "- Never invent action items or owners not mentioned.\n"
        "- If an owner is not assigned for an action item, flag it as UNASSIGNED.\n"
        "- If a deadline is not mentioned, flag it as NO DEADLINE SET.\n"
        "- Be specific to African enterprise and organizational context.\n"
        "- End with a one-sentence governance extraction verdict."
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a senior governance intelligence analyst specializing in African enterprise meeting management. You extract only what is explicitly stated and never fabricate information."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )

    analysis = response.choices[0].message.content

    confidence = "MEDIUM"
    if "HIGH" in analysis.upper():
        confidence = "HIGH"
    elif "LOW" in analysis.upper():
        confidence = "LOW"

    return AgentOutput(
        agent_name="Extraction Agent",
        analysis=analysis,
        confidence=confidence,
        items=[],
        flags=["ACTION_ITEMS_EXTRACTED", "DECISIONS_EXTRACTED"]
    )
