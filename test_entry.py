import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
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


def test_clean_run_gate():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    text = out.read_bytes().decode("utf-8")
    assert text == FINAL
    assert "\n" not in text
    assert 1 <= len(text) <= 900
    assert text.strip()
    for needle in ("$249", "30 walk-ins", "20%", "6 x $249", "$1,494", "Stripe", "3%", "$1,200", "TODAY", "$0 to start"):
        assert needle in text, needle
    gross = 6 * 249
    kept = gross * 0.971 - 249
    assert gross == 1494 and kept > 1150, kept
    assert FINAL.count("$249") >= 2


def test_deterministic():
    out = Path("/output/entry.txt")
    seen = []
    for _ in range(2):
        result = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
        assert result.returncode == 0, result.stderr
        seen.append(out.read_bytes())
    assert seen[0] == seen[1] == FINAL.encode("utf-8")


if __name__ == "__main__":
    test_clean_run_gate()
    test_deterministic()
    print("PASS chars=", len(FINAL), "bytes=", len(FINAL.encode("utf-8")))
