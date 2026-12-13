"""Deterministic baseline for synthetic dbt incident triage."""
import argparse
import json
from pathlib import Path


def triage(incident):
    error = incident['error']
    missing = 'unrecognized name' in error.lower() or 'column not found' in error.lower()
    return {
        'model': incident['model'],
        'evidence': [error],
        'hypothesis': 'Possible column reference or schema mismatch' if missing else 'Unknown failure category',
        'confidence': 'unverified',
        'next_steps': ['Inspect model SQL and upstream schema', 'Validate proposed change in development'] if missing else ['Collect logs and model dependencies'],
        'requires_human_approval': True,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('incident', type=Path)
    args = parser.parse_args()
    print(json.dumps(triage(json.loads(args.incident.read_text())), indent=2))
