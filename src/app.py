import json
import tempfile
from pathlib import Path

import streamlit as st

from pipeline.pipeline import CandidatePipeline
from projection.projector import Projector


st.set_page_config(
    page_title="Candidate Data Transformer",
    page_icon="",
    layout="wide"
)

st.title("Candidate Data Transformer")
st.write(
    "Upload the three candidate data sources and generate a canonical candidate profile."
)

st.divider()

csv_file = st.file_uploader(
    "Recruiter CSV",
    type=["csv"]
)

ats_file = st.file_uploader(
    "ATS JSON",
    type=["json"]
)

notes_file = st.file_uploader(
    "Recruiter Notes",
    type=["txt"]
)

config_file = st.file_uploader(
    "Projection Config (Optional)",
    type=["json"]
)

generate = st.button(
    "    Generate Canonical Profiles"
)

if generate:

    if csv_file is None or ats_file is None or notes_file is None:

        st.error(
            "Please upload all required files."
        )

    else:

        with tempfile.TemporaryDirectory() as temp_dir:

            temp_dir = Path(temp_dir)

            csv_path = temp_dir / "recruiter.csv"
            ats_path = temp_dir / "ats.json"
            notes_path = temp_dir / "notes.txt"

            csv_path.write_bytes(csv_file.read())
            ats_path.write_bytes(ats_file.read())
            notes_path.write_bytes(notes_file.read())

            config_path = None

            if config_file:

                config_path = temp_dir / "config.json"

                config_path.write_bytes(
                    config_file.read()
                )

            pipeline = CandidatePipeline(
                str(csv_path),
                str(ats_path),
                str(notes_path)
            )

            canonical_profiles = pipeline.run()

            projector = Projector(
                str(config_path) if config_path else None
            )

            output = []

            for profile in canonical_profiles:

                output.append(
                    projector.project(profile)
                )

            st.success(
                f"Successfully generated {len(output)} canonical profiles."
            )

            st.subheader(
                "Preview"
            )

            st.json(
                output[0]
            )

            json_data = json.dumps(
                output,
                indent=4
            )

            st.download_button(

                label="⬇ Download Output JSON",

                data=json_data,

                file_name="canonical_profiles.json",

                mime="application/json"
            )
            
            st.divider()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Profiles",
                len(output)
            )

            col2.metric(
                "Sources",
                "3"
            )

            avg_conf = round(
                sum(
                    p["overall_confidence"]
                    for p in output
                ) / len(output),
                2
            )

            col3.metric(
                "Avg Confidence",
                avg_conf
            )