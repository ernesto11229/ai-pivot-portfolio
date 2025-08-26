from pathlib import Path
from common.llm import chat

TRANSCRIPT = Path("data/transcripts/sample_meeting.txt")
OUT = Path("outputs/csm")
OUT.mkdir(parents=True, exist_ok=True)

def summary_prompt(t: str) -> str:
    return f"""You are a Customer Success assistant. Produce:
1) Five-bullet executive summary
2) Action items (who/what/when)
3) Risks/blockers

Transcript:
\"\"\"{t}\"\"\""""

def email_prompt(s: str) -> str:
    return f"""Write a short, formal client follow-up email with bullets for next steps and dates.
Base it strictly on this summary:
\"\"\"{s}\"\"\""""

def main():
    txt = TRANSCRIPT.read_text(encoding="utf-8")
    summary = chat(summary_prompt(txt), system="Senior CSM writing crisp summaries.", temperature=0.2)
    (OUT / "summary.txt").write_text(summary, encoding="utf-8")
    email = chat(email_prompt(summary), system="Senior CSM writing concise client emails.", temperature=0.2)
    (OUT / "follow_up_email.txt").write_text(email, encoding="utf-8")
    print("Created outputs/csm/summary.txt and outputs/csm/follow_up_email.txt")

if __name__ == "__main__":
    main()
