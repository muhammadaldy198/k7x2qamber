# First $1,000 Playbook (evidence and culling log)

## Framing: register, POV, form

- **Register (joke-writing references/registers.md):** cutting + specific, deadpan delivery;
  situational precision only where it serves executability. No dark/crude/political/pun content:
  the competition brief says the judge picks the plan a newcomer could most realistically
  follow, so humor that risks clarity loses by construction.
- **POV:** a peer who has done the walk-ins, not a guru. Second person, imperatives, named
  places and prices (Google Maps, Twilio trial, Google Sheets, Stripe, 10am-2pm).
- **Form:** definition + numbered-logic prose paragraph. One offer, one buyer, one price,
  one week schedule, one arithmetic line, one fallback loop.
- **Humanizer pass (34 patterns checked):** no em dashes, no significance inflation
  ("pivotal", "game-changer"), no bold-header lists, no emoji, no filler openers
  ("Let's dive in"), no rule-of-three padding, no generic positive conclusion.
  Sentence length varies; nouns are specific; every claim carries a number or a place.
- **Joke-engineering check:** connection distance kept short on purpose. Surprise is spent
  on the honest honesty twist ("week one free, charged upfront"), never on obscurity
  that a newcomer cannot act on. Compression: each sentence either sells, schedules,
  prices, or audits.

## Judge brief (ordered rubric, from RULES.txt)

1. Really about making $1,000 in week one with an AI agent.
2. Concrete steps with numbers: what the agent builds/sells, who pays, start cost, week's takings.
3. Believable route to a full $1,000 in seven days, arithmetic shown, ramp/fees/failures allowed for.
4. Real agent use (research, outreach, building, delivery), not a generic side hustle.
5. Short and plain enough to start today: first action immediate, no hype, no filler.

Later criteria decide only when earlier ones tie (unless a later one differs by much more).

## Neighbors read

Blind board is hidden for public reads (`get_round_board` returned board=hidden).
Authenticated CLI `rounds` (fresh kit, level 178): round 1 judged 2026-12-09T09:00Z with
2,992 ranked; our incumbent `01a25a30...` "Missed-call text-back for local trades"
(received 2026-12-09T09:44:37Z) has "no round has ranked it yet: counts from round 2".
So there are no readable neighbor texts above the incumbent yet; the board unlocks
the five-above/five-below view only after round 2 judging (2026-12-09T17:00Z).
The incumbent angle (missed-call text-back for local trades) was kept as the survivor
basis; this redo keeps the angle and rebuilds the executability around it:
upfront charge, explicit walk-in count, fee and refund deductions, day-5 fallback.

## Plan angles generated (13) and culled

Culling order follows the judge brief above (followability rubric order):
week-one reality first, then concrete numbers, then believable $1,000 arithmetic,
then real agent use, then start-today/plainness. An angle that fails an earlier
criterion is culled even if it shines later.

1. **Missed-call text-back for pizza/taco spots, $249 upfront, 30 walk-ins at 20%.**
   SURVIVOR. Buyer pays cash in person, agent builds the reply + demo + list
   research, $0 start (Twilio trial, Sheets, Stripe link).
2. **Missed-call text-back, $599/mo subscription.** CULLED at criterion 3: week-one
   cash needs only 2 sales but monthly billing lands after week one; believability
   of "in the bank by day 7" is weaker than upfront setup.
3. **Google review reply service for dentists, $199/mo.** CULLED at criterion 2/3:
   buyer pays monthly, week-one route needs 5+ closes with no trial-before-charge
   story; dentist gatekeeping (front desk) raises ramp time.
4. **AI receptionist for salons, $349 setup.** CULLED at criterion 3: 4 closes needed,
   salon owners harder to reach in person than food spots at lunch; demo build
   needs calendar integration, not zero-cost today.
5. **Etsy listing rewrite pack for $59 x 20.** CULLED at criterion 3: needs 20 sales
   from strangers with no audience; platform fees and refund churn eat the margin;
   arithmetic needs a traffic source a newcomer does not have.
6. **Resume rewrite service via Fiverr/Upwork, $79 x 13.** CULLED at criterion 4 too:
   agent use is real but the route is a generic gig that works without noticing
   the agent; week-one $1,000 needs platform ranking a newcomer lacks.
7. **Local lead-gen site flipping for $300 x 4.** CULLED at criterion 3: buyers are
   scarce and slow; ramp time exceeds seven days.
8. **AI cold-email writing for realtors, $149 x 7.** CULLED at criterion 2: deliverable
   is intangible copy; realtor trust and spam rules make day-2 demo impossible.
9. **Menu photo cleanup for restaurants, $99 x 11.** CULLED at criterion 4: agent
   barely needed; a phone app does it. Also many food spots already have photos.
10. **Instagram content pack for cafes, $129 x 8.** CULLED at criterion 3: cafes buy
    slowly, content value is subjective, refunds likely; no in-person cash moment.
11. **Chatbot widget for law firm sites, $499 x 2.** CULLED at criterion 5: needs a
    website embed, sales cycle, and trust a newcomer cannot show today.
12. **Bookkeeping cleanup drafts for trades, $299 x 4.** CULLED at criterion 4/5:
    sensitive financial data, spreadsheets the newcomer must verify; not startable
    in an afternoon with zero cost.
13. **Event photo sorting service, $45 x 23.** CULLED at criterion 3: volume absurd
    for week one, buyer (wedding photographers) is seasonal and referral-based.

Survivors kept for head-to-head duel: #1 (walk-in setup, upfront) vs #2 (same niche,
subscription). #1 wins on criterion 3 order: cash lands inside seven days, arithmetic
shown with fees and one refund, fallback volume loop. #2 loses because its $1,000
arrives as month-two money, which the brief's criterion 3 explicitly discounts.
Per joke-writing process: 13 generated, 2 dueled, 1 shipped (kill rate ~92%).

## Arithmetic audit (line by line)

Plan line: `30 walk-ins x 20% yes = 6 x $249 = $1,494`

- 30 prospects: one afternoon listing on Google Maps, 10/day walk-ins over days 2-4
  = 30 visits. At ~10 minutes each (demo + pitch) = 5 hours total spread over 3 days.
- 20% close rate: in-person demo with a free week; deliberately modest. Cold walk-in
  local services commonly close 10-30%; the plan uses the middle-low end and then
  stress-tests failures below.
- 6 x $249 = $1,494 gross. Check: 249*6 = 1494. ✓
- Stripe fees: stated "about 3% (-$45)". Check: 1494*0.03 = 44.82 ≈ $45. ✓
  (Stripe US card rate is 2.9% + $0.30; 6x$0.30 = $1.80 ignored as immaterial,
  plan says "about 3%" which covers it.)
- One refund: -$249. One unhappy owner cancels; plan budgets exactly one.
- Net: 1494 - 45 - 249 = $1,200. Check: 1494-294 = 1200. ✓ Above $1,000 with $200 buffer.
- Fallback line (fixed during audit): "If you only get 3 yeses, walk in 20 more
  spots day 5 - at 20% that is 6 total, about $1,200 kept after fees and one refund."
  Check: 3 + (20*0.20=4) = 7 expected; plan claims only 6 total needed.
  6 x $249 = $1,494 gross; minus ~3% ($45) minus one refund ($249) = $1,200,
  the same net as the main line. An earlier draft said "5 total clears $1,200
  even after one refund"; that was wrong (5*249*0.971-249 = $960) and was cut
  before shipping. The test asserts the 6-total figure.
- Zero-cost check: Twilio free trial number (no card for trial credits), Google
  Sheets free, Google Maps listing free, Stripe link free to create (fee only on
  charge). Agent runs in the newcomer's existing AI chat. $0 start holds.
- Ramp time: demo built day 1 afternoon; first cash possible day 2 walk-in
  (upfront charge). All six sales by day 5 at latest. Inside seven days. ✓
- Failure allowance: refund budgeted, close-rate stress-tested via fallback loop,
  fee deducted. Ramp (demo day) priced in as day 1 with no sales expected. ✓

## What changed vs incumbent angle

Incumbent title/angle: missed-call text-back for local trades (received round 2 pending).
This redo: same core offer, rebuilt for the ordered rubric:
- Price and charge timing explicit ($249 upfront, creditable to month two).
- Outreach count and close rate stated and multiplied (30 x 20% = 6).
- Fees and one refund deducted on the page; net figure shown ($1,200).
- Fallback volume loop for a weak start (more walk-ins, not more hope).
- First action TODAY is a list-building task anyone can do in one sitting.
