import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.models import MeetingInput, GovernanceBrief
from agents import extraction, drafting, monitor

SAMPLE_TRANSCRIPT = """
Meeting: Q2 Business Review
Date: June 7, 2026
Participants: Amina (CEO), Chidi (CFO), Ngozi (Head of Operations), Emeka (Sales Director)

Amina: Let us begin. Chidi, what is the status of the Q2 budget report?

Chidi: The report is 80 percent complete. I need two more days to finalize the numbers. There were some discrepancies in the Lagos office figures.

Amina: Okay. Chidi, please send the final budget report to all directors by Friday June 12th. No extensions.

Chidi: Understood.

Amina: Ngozi, the Abuja warehouse expansion — where are we?

Ngozi: We have three contractor quotes. I recommend we go with BuildRight Construction. Their quote is most competitive and they have experience with similar projects.

Amina: Approved. Ngozi, please issue the letter of intent to BuildRight by end of this week and copy the legal team.

Ngozi: Will do.

Amina: Emeka, the Q2 sales numbers are below target. What is the recovery plan?

Emeka: We have identified five enterprise accounts we can close before end of June. I will personally follow up with each of them this week.

Amina: Good. Emeka, I want a written recovery plan on my desk by Wednesday June 10th. Include projected revenue and timeline.

Emeka: Noted.

Amina: One more item. We still do not have a vendor for the new CRM system. This has been pending for three months. Who is owning this?

Chidi: That fell through the cracks. I apologize.

Amina: This cannot continue. Chidi, you will own the CRM vendor selection. Present three shortlisted vendors at our next meeting on June 21st.

Chidi: I will handle it.

Amina: Good. Next meeting is June 21st, same time. Let us close here.
"""

def print_section(title: str, content: str):
    print("\n" + "="*60)
    print(title)
    print("="*60)
    print(content)
    print("="*60)

def run_governai(transcript: str, title: str = "", participants: list = [], date: str = ""):
    print("\n" + "="*60)
    print("GOVERNAI - AFRICAN ENTERPRISE GOVERNANCE INTELLIGENCE")
    print("="*60)
    print(f"Meeting: {title}")
    print(f"Date: {date}")
    print("="*60)

    meeting = MeetingInput(
        transcript=transcript,
        meeting_title=title,
        participants=participants,
        date=date
    )

    brief = GovernanceBrief(meeting=meeting)

    print("\n[1/3] Extraction Agent analyzing transcript...")
    brief.extraction = extraction.run(meeting)
    print(f"      Confidence: {brief.extraction.confidence}")
    print(f"      Flags: {', '.join(brief.extraction.flags)}")

    print("\n[2/3] Drafting Agent preparing communications...")
    brief.drafting = drafting.run(meeting, brief.extraction.analysis)
    print(f"      Confidence: {brief.drafting.confidence}")
    print(f"      Flags: {', '.join(brief.drafting.flags)}")

    print("\n[3/3] Monitor Agent assessing execution risk...")
    brief.monitor = monitor.run(meeting, brief.extraction.analysis)
    print(f"      Confidence: {brief.monitor.confidence}")
    print(f"      Flags: {', '.join(brief.monitor.flags)}")

    print_section("GOVERNANCE EXTRACTION", brief.extraction.analysis)
    print_section("DRAFTED COMMUNICATIONS", brief.drafting.analysis)
    print_section("EXECUTION RISK AND MONITORING PLAN", brief.monitor.analysis)

    print("\n" + "="*60)
    print("GOVERNANCE BRIEF COMPLETE")
    print("="*60)
    print(f"Extraction Confidence: {brief.extraction.confidence}")
    print(f"Drafting Confidence:   {brief.drafting.confidence}")
    print(f"Monitor Confidence:    {brief.monitor.confidence}")
    print("="*60)

    return brief

if __name__ == "__main__":
    run_governai(
        transcript=SAMPLE_TRANSCRIPT,
        title="Q2 Business Review",
        participants=["Amina (CEO)", "Chidi (CFO)", "Ngozi (Head of Operations)", "Emeka (Sales Director)"],
        date="June 7, 2026"
    )
