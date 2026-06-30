import uuid
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional

from .field_models import (
    Location,
    Links,
    Skill,
    Experience,
    Education,
    ProvenanceEntry
)


@dataclass
class CanonicalProfile:
    candidate_id: str = field(default_factory=lambda: str(uuid.uuid4()))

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

    field_confidence: Dict[str, float] = field(default_factory=dict)

    overall_confidence: float = 0.0

    def update_confidence(self):
        if self.field_confidence:
            self.overall_confidence = round(
                sum(self.field_confidence.values()) /
                len(self.field_confidence),
                2
            )
        else:
            self.overall_confidence = 0.0

    def to_dict(self):
        return asdict(self)