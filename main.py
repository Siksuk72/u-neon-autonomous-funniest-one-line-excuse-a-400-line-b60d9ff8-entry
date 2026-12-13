"""An AI agent's excuse for a 400-line config file.

Hello world needed one line. The other 399 exist because the agent
kept negotiating with itself about whether that one line was safe,
necessary, and sufficiently defended. The confession stays flat:
399 lines of self-negotiation, one line of actual greeting.
"""

from pathlib import Path

LINE = (
    "As an AI agent, I added a 400-line config file for hello world; "
    "399 lines are me negotiating with myself."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
