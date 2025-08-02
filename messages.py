from dataclasses import dataclass
from typing import Optional

@dataclass
class Prepare:
    proposer_id: str
    proposal_id: int

@dataclass
class Promise:
    to_proposer_id: str
    from_acceptor_id: str
    promised_id: int
    accepted_id: Optional[int]
    accepted_value: Optional[str]

@dataclass
class Accept:
    proposer_id: str
    proposal_id: int
    value: str

@dataclass
class Accepted:
    from_acceptor_id: str
    proposal_id: int
    value: str

