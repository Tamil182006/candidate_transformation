from models.field_models import ProvenanceEntry
from utils.constants import (
    SOURCE_CONFIDENCE,
    VALIDATION_BONUS,
    MAX_CONFIDENCE
)


def create_provenance(
    field,
    value,
    source,
    method,
    validated=False
):
    """
    Creates a ProvenanceEntry object.
    """

    confidence = SOURCE_CONFIDENCE.get(source.lower(), 0.50)

    if validated:
        confidence += VALIDATION_BONUS

    confidence = min(confidence, MAX_CONFIDENCE)

    return ProvenanceEntry(
        field=field,
        value=str(value) if value is not None else None,
        source=source,
        method=method,
        confidence=round(confidence, 2)
    )


def add_provenance(
    record,
    field,
    value,
    source,
    method,
    validated=False
):
    """
    Creates a provenance entry and directly
    appends it to the ExtractedRecord.
    """

    if value is None:
        return

    if isinstance(value, str):

        if value.strip() == "":
            return

    provenance = create_provenance(
        field=field,
        value=value,
        source=source,
        method=method,
        validated=validated
    )

    record.provenance.append(provenance)