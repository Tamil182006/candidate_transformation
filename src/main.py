import argparse
import json

from pipeline.pipeline import CandidatePipeline
from projection.projector import Projector

from utils.logger import logger


def main():

    parser = argparse.ArgumentParser(
        description="Multi-Source Candidate Data Transformer"
    )

    parser.add_argument(
        "--csv",
        required=True,
        help="Path to recruiter CSV"
    )

    parser.add_argument(
        "--ats",
        required=True,
        help="Path to ATS JSON"
    )

    parser.add_argument(
        "--notes",
        required=True,
        help="Path to recruiter notes"
    )

    parser.add_argument(
        "--config",
        default=None,
        help="Projection config JSON"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Output JSON file"
    )

    args = parser.parse_args()

    logger.info(
        "Starting Candidate Transformation Pipeline..."
    )

    # -------------------------------------------------
    # Build Canonical Profiles
    # -------------------------------------------------

    pipeline = CandidatePipeline(
        args.csv,
        args.ats,
        args.notes
    )

    canonical_profiles = pipeline.run()

    # -------------------------------------------------
    # Projection Layer
    # -------------------------------------------------

    projector = Projector(
        args.config
    )

    projected_profiles = []

    for profile in canonical_profiles:

        projected_profiles.append(
            projector.project(profile)
        )

    # -------------------------------------------------
    # DEBUG MODE
    # Save only first 4 profiles
    # -------------------------------------------------

    debug_profiles = projected_profiles

    with open(
        args.output,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            debug_profiles,
            file,
            indent=4,
            ensure_ascii=False
        )

    logger.info(
        f"Successfully wrote {len(debug_profiles)} profile(s) to {args.output}"
    )

    # -------------------------------------------------
    # Print first 4 profiles
    # -------------------------------------------------

    print("\n" + "=" * 80)
    print("FIRST 4 OUTPUT PROFILES")
    print("=" * 80)

    for index, profile in enumerate(debug_profiles, start=1):

        print(f"\nPROFILE {index}")
        print("-" * 80)
        print(json.dumps(profile, indent=4, ensure_ascii=False))

    print("\n" + "=" * 80)
    print("TRANSFORMATION COMPLETE")
    print("=" * 80)
    print(f"Canonical Profiles : {len(canonical_profiles)}")
    print(f"Profiles Saved     : {len(debug_profiles)}")
    print(f"Saved To           : {args.output}")
    print("=" * 80)


if __name__ == "__main__":
    main()