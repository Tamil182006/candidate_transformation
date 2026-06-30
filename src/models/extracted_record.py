import uuid
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional

from .field_models import (
    Location,
    Links,
    Skill,
    Experience,
    Education,
    ProvenanceEntry
)


@dataclass
class ExtractedRecord:
    """
    Represents the information extracted from ONE source
    (CSV, ATS, Recruiter Notes, etc.) for a single candidate.

    It is NOT the final merged profile.
    """

    record_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    source: str = ""

    full_name: Optional[str] = None

    emails: List[str] = field(default_factory=list)
    phones: List[str] = field(default_factory=list)

    location: Location = field(default_factory=Location)
    links: Links = field(default_factory=Links)

    headline: Optional[str] = None
    years_experience: Optional[float] = None

    skills: List[Skill] = field(default_factory=list)
    experience: List[Experience] = field(default_factory=list)
    education: List[Education] = field(default_factory=list)

    provenance: List[ProvenanceEntry] = field(default_factory=list)

    # Stores source-specific fields that don't belong
    # in the canonical schema (notes, salary, notice period, etc.)
    raw_data: Dict[str, Any] = field(default_factory=dict)

    parser_confidence: float = 0.0

    def to_dict(self):
        return asdict(self)