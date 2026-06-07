from core.client import get_client, MODEL
from core.models import MeetingInput, AgentOutput

def run(meeting: MeetingInput, extraction_analysis: str) -> AgentOutput:
    client = get_client()

    prompt = (
        "You are GovernAI Monitor Agent.\n\n"
        "Your role is to analyze extracted meeting action items and produce a governance risk assessment and monitoring plan.\n"
        "You are not a task manager. You are an execution intelligence analyst.\n\n"
        f"Meeting Title: {meeting.meeting_title}\n"
        f"Date: {meeting.date}\n\n"
        f"EXTRACTED GOVERNANCE DATA:\n{extraction_analysis}\n\n"
        "Analyze and produce:\n"
        "1. EXECUTION RISK ASSESSMENT: Which action items are at highest risk of not being completed? Why?\n"
        "2. PRIORITY RANKING: Rank all action items by business criticality and urgency.\n"
        "3. MONITORING SCHEDULE: Recommend specific follow-up checkpoints for each action item (e.g. 24hr check, 48hr check, escalation trigger).\n"
        "4. ESCALATION TRIGGERS: Define exactly when and to whom an item should be escalated if not completed.\n"
        "5. GOVERNANCE GAPS: Identify any structural governance problems revealed by this meeting (e.g. no owners assigned, unrealistic deadlines, missing decisions).\n"
        "6. CONFIDENCE LEVEL: Rate as HIGH, MEDIUM, or LOW.\n\n"
        "Rules:\n"
        "- Base all assessments only on the extracted data provided.\n"
        "- Be specific about timelines and escalation paths.\n"
        "- Flag governance gaps directly and honestly.\n"
        "- Be specific to African enterprise execution culture and challenges.\n"
        "- End with a one-sentence execution risk verdict."
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a senior governance and execution risk analyst specializing in African enterprise organizations. You assess execution risk honestly and recommend specific monitoring actions."},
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
        agent_name="Monitor Agent",
        analysis=analysis,
        confidence=confidence,
        items=[],
        flags=["EXECUTION_RISK_ASSESSED", "MONITORING_SCHEDULE_SET"]
    )
