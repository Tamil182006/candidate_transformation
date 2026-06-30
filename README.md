# Candidate Data Transformer

## Overview

Candidate Data Transformer is a deterministic data processing pipeline developed as part of the Eightfold AI assessment.

The system transforms heterogeneous candidate information collected from multiple independent sources into a single canonical candidate profile. It normalizes inconsistent values, resolves conflicts using deterministic rules, preserves provenance for every extracted field, computes confidence scores, and supports configurable output projection through runtime configuration.

The implementation emphasizes explainability, robustness, and modularity while ensuring that identical inputs always produce identical outputs.

---

## Features

- Multi-source candidate parsing
- Deterministic conflict resolution
- Canonical candidate profile generation
- Data normalization
- Provenance tracking
- Field-level confidence scoring
- Overall confidence calculation
- Runtime output projection
- Output validation
- Error handling and logging
- Command Line Interface
- Streamlit-based user interface

---

## Input Sources

The pipeline accepts the following input sources:

1. Recruiter CSV
2. ATS JSON Export
3. Recruiter Notes (Text File)

Each source is parsed independently before merging.

---

## Processing Pipeline

The system follows the pipeline below:

```
Recruiter CSV
        │
ATS JSON Export
        │
Recruiter Notes
        │
        ▼
    Parsing Layer
        ▼
   Normalization
        ▼
Canonical Resolver
        ▼
Provenance Tracking
        ▼
Confidence Scoring
        ▼
Projection Layer
        ▼
Output Validation
        ▼
 Final JSON Output
```

---

## Canonical Candidate Schema

Each candidate is transformed into a canonical profile containing:

- Candidate ID
- Full Name
- Email Addresses
- Phone Numbers
- Location
- Links
- Headline
- Years of Experience
- Skills
- Experience
- Education
- Provenance
- Field Confidence
- Overall Confidence

---

## Normalization

The following values are normalized before merging:

| Field | Normalization |
|--------|---------------|
| Name | Standard formatting |
| Email | Lowercase |
| Phone | E.164 format |
| Company | Canonical company names |
| Job Title | Canonical job titles |
| Skills | Canonical skill names |
| URLs | Standardized HTTPS URLs |

---

## Merge Strategy

Source priority is deterministic:

```
Recruiter CSV
      ↓
ATS JSON
      ↓
Recruiter Notes
```

Merge policy:

- Scalar fields use the highest-priority valid value.
- Arrays are merged and deduplicated.
- Experience records are canonicalized before duplicate removal.
- Provenance is preserved for every extracted value.
- Missing values are represented as `null`.

---

## Confidence Model

Field confidence is computed using the highest confidence assigned to the selected value.

Overall confidence is computed using:

- Source confidence
- Agreement between multiple sources after canonicalization

This ensures that agreement across trusted sources increases confidence while remaining deterministic.

---

## Projection Layer

The canonical profile remains independent of output format.

Projection is performed using a runtime JSON configuration.

Supported features include:

- Field selection
- Field renaming
- Path mapping
- Confidence inclusion
- Missing value handling
- Schema validation

---

## Project Structure

```
candidate-transformer/
│
├── config/
│   ├── default.json
│   └── custom.json
│
├── inputs/
│
├── output/
│
├── src/
│   ├── app.py
│   ├── main.py
│   ├── merge/
│   ├── models/
│   ├── normalization/
│   ├── parsers/
│   ├── pipeline/
│   ├── projection/
│   ├── validation/
│   └── utils/
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
cd candidate-transformer
```

Install the required dependencies.

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Option 1 — Streamlit Interface

Launch the Streamlit application.

```bash
streamlit run src/app.py
```

Using the interface:

1. Upload `recruiter.csv`
2. Upload `ats.json`
3. Upload `recruiter_notes.txt`
4. (Optional) Upload `custom.json`
5. Click **Generate Profiles**
6. Preview the generated profiles
7. Download the output JSON

---

### Option 2 — Command Line Interface

Generate the default canonical output.

```bash
cd src

python main.py \
--csv ../inputs/recruiter.csv \
--ats ../inputs/ats.json \
--notes ../inputs/recruiter_notes.txt \
--output ../output/default_output.json
```

Generate a custom projected output.

```bash
cd src

python main.py \
--csv ../inputs/recruiter.csv \
--ats ../inputs/ats.json \
--notes ../inputs/recruiter_notes.txt \
--config ../config/custom.json \
--output ../output/custom_output.json
```

---

## Configuration

Projection is controlled through a runtime JSON configuration.

Example:

```json
{
  "fields": [
    {
      "path": "full_name"
    },
    {
      "path": "primary_email",
      "from": "emails[0]"
    }
  ],
  "include_confidence": true,
  "on_missing": "null"
}
```

---

## Output

The pipeline produces a JSON file containing one canonical candidate profile per candidate.

Each profile includes:

- Canonical data
- Provenance
- Field confidence
- Overall confidence

The output schema may be customized through the projection configuration.

---

## Error Handling

The pipeline is designed to continue processing even when individual records contain errors.

Handled scenarios include:

- Missing files
- Invalid records
- Partial candidate information
- Duplicate values
- Malformed recruiter notes
- Invalid projection configuration

Errors are logged without terminating the entire pipeline.

---

## Design Principles

The implementation follows the following principles:

- Deterministic processing
- Explainable transformations
- Canonical data representation
- Modular architecture
- Runtime configurability
- Fail-soft error handling
- Separation of canonical representation and output projection

---

## Technologies Used

- Python
- Streamlit
- JSON
- CSV
- Regular Expressions
- Object-Oriented Programming

---

## Author

Tamil Vanddan

Eightfold AI Assessment Submission