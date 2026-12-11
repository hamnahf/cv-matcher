# CV Matching Assistant

A command-line tool in **Python** that compares a CV with a job description. It shows which skills match, which are missing, and an overall match score. An optional mode asks a **language model (LLM) API** for honest suggestions.

## Example

```bash
python matcher.py sample_data/cv.txt sample_data/job.txt
```

```
Match score: 46%

Skills the job asks for that you have (6):
  communication, git, machine learning, python, sql, teamwork

Skills the job asks for that are missing (7):
  api, docker, generative ai, javascript, llm, problem solving, prompt engineering
```

## How to run it

You need Python 3.10 or newer.

```bash
pip install -r requirements.txt

# 1. Basic mode: works offline, no account needed
python matcher.py my_cv.txt job_description.txt

# 2. Optional LLM mode: also gives suggestions
export ANTHROPIC_API_KEY="your-key-here"      # Windows PowerShell: $env:ANTHROPIC_API_KEY="your-key-here"
python matcher.py my_cv.txt job_description.txt --llm

# Run the tests
pytest
```

Save your CV and the job description as plain `.txt` files first (copy and paste the text).

> **Keep your API key secret.** Never write it into a file in this repository. The `.gitignore` already ignores `.env` files.

## How it works

1. `skills.py` holds a list of about 60 skills and their alternative spellings (for example "ML" means "machine learning").
2. `extract_skills()` in `matcher.py` searches a text for those skills. It matches whole words only, so "Java" is not found inside "JavaScript" and "SQL" is not found inside "MySQL". Symbols are handled, so "C++" and "C#" work.
3. `compare()` finds the skills the job asks for, checks which ones the CV has, and calculates the score: matched skills divided by skills the job asks for.
4. With `--llm`, the matched and missing skills plus both texts are sent to a language model with a prompt that forbids inventing experience. It returns reworded bullet points and two small project ideas.

## Limitations

- It only knows the skills in `skills.py`. Add your own to the list.
- It reads words, not meaning. A job asking for "Python **or** JavaScript" counts JavaScript as missing.
- The score is a rough guide, not a prediction of what a recruiter or an applicant tracking system will do.
- The LLM mode is covered by a test that uses a stand-in client, but I have not run it against the live API in this repository. Try it with your own key before relying on it.

## What I learned

- Text processing with regular expressions, including tricky cases like `c++` and word boundaries.
- Building a command-line tool with `argparse`.
- Calling an LLM API and writing a prompt with clear rules.
- Testing code that calls an outside service by using a fake client.

## Possible next steps

- Read skills from the job description automatically instead of a fixed list.
- Support PDF files.
- Show the score as a small chart.
