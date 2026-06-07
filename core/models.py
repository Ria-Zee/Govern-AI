from dataclasses import dataclass, field
from typing import List

@dataclass
class MeetingInput:
    transcript: str
    meeting_title: str = ""
    participants: List[str] = field(default_factory=list)
    date: str = ""

@dataclass
class AgentOutput:
    agent_name: str
    analysis: str
    confidence: str
    items: List[str] = field(default_factory=list)
    flags: List[str] = field(default_factory=list)

@dataclass
class GovernanceBrief:
    meeting: MeetingInput
    extraction: AgentOutput = None
    context: AgentOutput = None
    drafting: AgentOutput = None
    monitor: AgentOutput = None
    final_brief: str = ""
