from dataclasses import dataclass, field, asdict
from typing import List, Optional


@dataclass
class Location:
    city: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None

    def to_dict(self):
        return asdict(self)


@dataclass
class Links:
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    other: List[str] = field(default_factory=list)

    def to_dict(self):
        return asdict(self)


@dataclass
class Skill:
    name: str
    confidence: float = 0.0
    sources: List[str] = field(default_factory=list)

    def to_dict(self):
        return asdict(self)


@dataclass
class Experience:
    company: Optional[str] = None
    title: Optional[str] = None
    start: Optional[str] = None
    end: Optional[str] = None
    summary: Optional[str] = None

    def to_dict(self):
        return asdict(self)


@dataclass
class Education:
    institution: Optional[str] = None
    degree: Optional[str] = None
    field: Optional[str] = None
    end_year: Optional[int] = None

    def to_dict(self):
        return asdict(self)


@dataclass
class ProvenanceEntry:
    field: str
    value: Optional[str]
    source: str
    method: str
    confidence: float = 0.0

    def to_dict(self):
        return asdict(self)