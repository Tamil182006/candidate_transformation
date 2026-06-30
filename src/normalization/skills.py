from models.field_models import Skill
from utils.constants import SKILL_MAP
from utils.helpers import remove_duplicates


def normalize_skill(skill):
    """
    Convert a skill to its canonical name.

    Examples:
        python -> Python
        py -> Python
        js -> JavaScript
    """

    if skill is None:
        return None

    skill = str(skill).strip()

    if skill == "":
        return None

    key = skill.lower()

    return SKILL_MAP.get(key, skill)


def normalize_skills(skills):
    """
    Normalize a list of skills and remove duplicates.
    """

    normalized = []

    for skill in skills:

        canonical = normalize_skill(skill)

        if canonical:
            normalized.append(canonical)

    return remove_duplicates(normalized)


def build_skill_objects(skills, confidence, source):
    """
    Convert a list of skill names into Skill objects.
    """

    skill_objects = []

    for skill in normalize_skills(skills):

        skill_objects.append(
            Skill(
                name=skill,
                confidence=confidence,
                sources=[source]
            )
        )

    return skill_objects