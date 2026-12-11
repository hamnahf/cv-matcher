"""CV Matching Assistant.

Compares a CV with a job description and shows which skills match,
which are missing, and an overall match score.

Basic use (works offline, no account needed):
    python matcher.py sample_data/cv.txt sample_data/job.txt

With ideas from a language model (needs an Anthropic API key):
    python matcher.py sample_data/cv.txt sample_data/job.txt --llm
"""

import argparse
import os
import re
import sys
from pathlib import Path

from skills import SKILLS


def _pattern(term: str) -> re.Pattern:
    """Regex that finds `term` as a whole word.

    The usual \\b word boundary does not work for terms like "c++" or "c#",
    so we check the characters before and after by hand. This also stops
    "java" from matching inside "javascript" and "sql" inside "mysql".
    """
    return re.compile(rf"(?<![a-z0-9+#]){re.escape(term)}(?![a-z0-9+#])")


# Build every pattern once, at start-up.
_PATTERNS = {
    skill: [_pattern(name) for name in [skill, *aliases]] for skill, aliases in SKILLS.items()
}


def extract_skills(text: str) -> set[str]:
    """Return the set of known skills that appear in `text`."""
    text = text.lower()
    return {skill for skill, patterns in _PATTERNS.items() if any(p.search(text) for p in patterns)}


def compare(cv_text: str, job_text: str) -> dict:
    """Compare the skills in a CV with the skills a job asks for."""
    cv_skills = extract_skills(cv_text)
    job_skills = extract_skills(job_text)

    matched = job_skills & cv_skills
    missing = job_skills - cv_skills
    score = round(100 * len(matched) / len(job_skills)) if job_skills else 0

    return {
        "score": score,
        "matched": sorted(matched),
        "missing": sorted(missing),
        "extra": sorted(cv_skills - job_skills),  # on the CV, but the job did not ask
    }


def format_report(result: dict) -> str:
    lines = [
        f"Match score: {result['score']}%",
        "",
        f"Skills the job asks for that you have ({len(result['matched'])}):",
        "  " + (", ".join(result["matched"]) or "none"),
        "",
        f"Skills the job asks for that are missing ({len(result['missing'])}):",
        "  " + (", ".join(result["missing"]) or "none"),
    ]
    return "\n".join(lines)


def llm_suggestions(cv_text: str, job_text: str, result: dict) -> str:
    """Ask a language model for honest, practical advice (optional).

    Needs `pip install anthropic` and the ANTHROPIC_API_KEY environment variable.
    """
    try:
        import anthropic
    except ImportError:
        return "The 'anthropic' package is not installed. Run: pip install anthropic"

    if not os.environ.get("ANTHROPIC_API_KEY"):
        return "No API key found. Set the ANTHROPIC_API_KEY environment variable first."

    prompt = f"""You help a student improve a CV for one specific job.

Rules:
- Never invent experience. Only suggest wording based on what the CV already says.
- Be short and concrete.

Matched skills: {", ".join(result["matched"]) or "none"}
Missing skills: {", ".join(result["missing"]) or "none"}

CV:
{cv_text}

Job description:
{job_text}

Give me:
1. Three CV bullet points that could be reworded to show matching skills more clearly (truthfully).
2. Two small projects (a weekend each) that would fill the most important missing skills.
"""
    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=700,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare a CV with a job description.")
    parser.add_argument("cv", type=Path, help="text file with your CV")
    parser.add_argument("job", type=Path, help="text file with the job description")
    parser.add_argument("--llm", action="store_true", help="also ask a language model for suggestions")
    args = parser.parse_args(argv)

    for path in (args.cv, args.job):
        if not path.exists():
            print(f"File not found: {path}", file=sys.stderr)
            return 1

    cv_text = args.cv.read_text(encoding="utf-8")
    job_text = args.job.read_text(encoding="utf-8")

    result = compare(cv_text, job_text)
    print(format_report(result))

    if args.llm:
        print("\n--- Suggestions from the language model ---\n")
        print(llm_suggestions(cv_text, job_text, result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
