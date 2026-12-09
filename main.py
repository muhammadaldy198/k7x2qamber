from pathlib import Path

FINAL = (
    "Sell local pizza and taco spots a $249 setup: your agent builds a missed-call "
    "text-back (free Twilio trial number) that replies 'Sorry we missed you - "
    "want a table or pickup?' and logs the caller in Google Sheets. $0 to start: "
    "no website, no ads, no code written today. TODAY: list 30 busy spots on "
    "Google Maps (4.2+ stars, phone listed); ask the agent for the exact text, "
    "a 60-second fake-missed-call demo, and a Stripe payment link. Days 2-4: "
    "walk in 10am-2pm, play the demo, offer week one free, charge $249 upfront, "
    "creditable to month two. Math: 30 walk-ins x 20% yes = 6 x $249 = $1,494. "
    "Stripe takes about 3% (-$45), one refund (-$249) leaves about $1,200 by "
    "day 7. If you only get 3 yeses, walk in 20 more spots day 5 - at 20% that "
    "is 6 total, about $1,200 kept after fees and one refund."
)


def main() -> None:
    assert 1 <= len(FINAL) <= 900 and FINAL.strip() and "\n" not in FINAL
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FINAL, encoding="utf-8")


if __name__ == "__main__":
    main()
