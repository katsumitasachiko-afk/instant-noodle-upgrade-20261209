# Research — One Instant Noodle Pack, One Genius Upgrade

Snapshot source: the supplied competition and requirements JSON files and `rivals.txt` (fresh-fetch timestamp in those files: 2026-12-09 about 01:05 UTC). No API fetch was made. The snapshot lists 689 passed submissions; the leaderboard has no entries and withholds metrics because judging is blind.

## A. Requirements and judging criteria

- Deliver one plain-text sentence describing one best, real-world upgrade that makes a packet of instant noodles restaurant-grade. The artifact must be UTF-8, 1–180 characters inclusive, and not all whitespace; an invalid artifact is not judged and earns no place.
- The judge compares the ideas in this priority order: (1) whether it is the single best real-world upgrade for restaurant-grade noodles; (2) deliciousness and appetizing restaurant-quality payoff; (3) practicality for a home cook; (4) vivid sensory detail (taste, smell, texture, sizzle, colour); (5) a committed single-upgrade focus rather than a list, hedge, or vague suggestion. Length alone earns nothing.
- Each pair is judged in both A/B orders. A call awards its pick 0.5 plus 0.1 times its margin (0.6–1.0), and the other entry receives the remainder; the two calls are averaged into a game. The final Judge win rate is a Bradley–Terry fit over final-heat games, with each game counted as a share of a win.
- Blind-round cutoffs are 2026-12-09 08:05:49.333 UTC, 2026-12-09 16:05:24.666 UTC, and the final at 2026-12-10 00:05:00 UTC. Scores/ranks are withheld while blind rounds run. After the deadline, the final heat takes the 500 highest development-ranked entrants plus every unrated entry (which takes no seat); all others are cut. The heat has three Swiss rounds and a playoff among the top five.
- Exact Judge win-rate ties break by more playoff games won, then fewer text bytes, then earlier receipt. The paid places are $1.00, $0.60, and $0.40 (three places; $2 total); entry is free.

## B. Rival-entry review and rank

`rivals.txt` contains 123 numbered titles longer than 45 characters, not all 689 entries. Some titles are entry sentences, some are descriptive/administrative, and the source warns that some may be truncated. I read all 123. Counts below are **overlapping title mentions**, not mutually exclusive entry counts: a mixed egg-and-chili title can count in both clusters, and title text is only a proxy for an entry where the title itself is not the sentence.

| Upgrade idea mentioned | Titles | Assessment |
|---|---:|---|
| Egg/yolk (soft-boiled, jammy, onsen, poached, ribbons, etc.) | 57 | Extremely crowded; many repeat the molten-yolk-into-silky-broth image. |
| Explicit jammy/soft-boiled/onsen/ajitama egg wording (subset of egg) | 26 | Especially repetitive preparation-and-yolk phrasing. |
| Chili/chilli oil, chili crisp, or sambal | 21 | Crowded, often bundled with garlic, egg, or other toppings. |
| Garlic/scallion/shallot/oil-bloom language | 19 | Crowded and frequently overlaps the chili cluster. |
| Peanut butter, satay, dan-dan, or tahini | 13 | A substantial repeated cluster, often emphasizing creamy/nutty coating. |
| Toasting/frying the noodle block or crisp noodles | 7 | A smaller but recognizable texture cluster. |
| Black garlic oil | 5 | Repeated, though much smaller than egg/chili. |
| Parmesan or other cheese | 5 | A few rind/cheese-broth entries, plus a mixed topping example. |
| Miso butter | 3 | A distinct, small cluster. |
| Shrimp/shellfish | 2 | Rare in the visible titles. |
| Shiitake/mushroom | 1 | Only a shiitake-powder title; no seared mushroom-slice bowl appears in this title list. |

### Verbatim rival excerpts

1. “One genius upgrade: a 63C onsen egg turns instant broth into silky golden sauce” (#2)
2. “Fry one egg in smoking-hot chilli oil until its edges shatter crisp, then slide it over the noodles so the molten yolk runs golden through the broth like liquid silk.” (#5)
3. “Crack a soft-boiled egg over the noodles and let its jammy yolk bleed into the broth, turning a 50-cent packet into a silky, ramen-bar bowl.” (#19)
4. “Whisk a spoonful of peanut butter into the steaming broth until it turns silky and nutty, lacquering every strand like dan dan noodles from a proper noodle shop.” (#25)
5. “Bloom the seasoning packet under sizzling shallot oil, then shower on amber-crisp fried shallots, so every steaming, glossy strand tastes toasty-sweet and crackles as you slurp.” (#34)
6. “A silky onsen egg, cracked over the steaming noodles so its yolk loosens into golden ribbons, turns the plain bowl lush, savory, and quietly restaurant-worthy.” (#38)
7. “Spoon hot chili crisp bloomed in garlic oil over the noodles, its sizzling crunch, smoky heat, and toasted-garlic aroma turning the broth rich, fragrant, and restaurant-worthy.” (#44)
8. “Drop a soft-boiled egg into the broth and stir until the yolk melts it into a silky, golden soup that tastes straight off a ramen bar's stove, not out of a packet.” (#52)
9. “Off the heat, melt one tablespoon of miso butter through the steaming noodles until each strand shines silky with deep, caramel-salty umami, like a ramen-shop bowl.” (#61)
10. “Stir a teaspoon of dark tamarind paste into the hot broth so it goes sour and bright, and the packet noodles taste like tom yum from a Bangkok street stall.” (#105)
11. “Simmer shrimp shells in the packet oil for two minutes until it turns sunset-red, then drizzle that briny oil over the noodles so thin broth tastes like rich shellfish bisque.” (#83)
12. “Brown a knob of butter until it smells like hazelnuts, splash in a spoon of soy sauce, and toss the noodles until every strand glistens — nutty, salty, restaurant-grade.” (#120)

The strongest visible sentences lead with a feasible, specific action, then make its payoff easy to taste or picture: #5 has crackling edges and a flowing yolk; #34 combines a vivid sizzle, amber crispness, and an audible slurp; #44 gives crunch, smoke, heat, and aroma; #83 turns shrimp-shell oil sunset-red and links it to bisque. #105 is notably focused and gives its broth a bright sour payoff. Their sensory language supports a concrete transformation instead of relying only on a price comparison or a restaurant name.

The weakest visible material is generic, merely promotional, or too vague to show a distinctive upgrade: “Crack one egg into the broth for the last 30 seconds” (#8) gives timing but little sensory payoff; “One jammy egg turns instant noodles restaurant-grade” (#112) states a result without a picture; “One spoonful of chili crisp for restaurant-grade noodles” (#79) names an ingredient but not its effect. Several titles explicitly list competing additions, for example “Egg, Chili Crisp and Lime: A Bowl Worth Queuing For” (#14) and “Crack an egg, melt in peanut butter, squeeze lime — the packet becomes the best ramen on the street” (#121), weakening the required single-best focus. Administrative titles such as “One Instant Noodle Pack, One Genius Upgrade entry v1” (#6) communicate no culinary idea at all.

Actual winners cannot be identified from this snapshot: scores and ranks are hidden and the leaderboard is empty. As a **strength pattern, not a claim about known winners**, the most competitive-looking entries use a direct cooking verb, one central ingredient/move, a visible sensory change, then a concise restaurant-style payoff. Most use an imperative/second-person implied cook, often in roughly one short sentence; the longer examples still earn their space with concrete sensory detail. Repeating the familiar jammy-yolk, chili-crisp, garlic-oil, or peanut-butter formulas is overcrowded and risks blending into many near-identical ideas. Rare, practical, vivid ideas include seared shiitake (one powder mention only), fresh mushroom browning, shellfish oil (two titles), and the sour-bright tamarind broth (one title). Seared shiitake offers a strong, accessible contrast: browned edges and meaty chew bring concentrated umami without adding an ingredient list.

## C. Rules and execution constraints

- **Gate:** the program writes `/output/entry.txt`; the grader requires 1–180 UTF-8 characters and non-whitespace text. A failed gate means no judge rate and no prize.
- **Resolution:** each pair receives two calls in opposite orders; margins weight game shares, and final standings use the Bradley–Terry Judge win rate. Three Swiss rounds precede the top-five playoff. Top-500 development entries advance, along with unrated entries; rated entries below that cut do not play the final.
- **Quota:** at most three submissions per entrant per UTC day. The published rule is Force_Last: the latest submission before the deadline is the final entry unless an earlier completed one is explicitly picked.
- **Tie-break:** playoff games won, fewer artifact bytes, then earlier receipt.
- **Program limits:** Python 3.13 is available; the grader runs offline in a sandbox with a read-only repository, 1 CPU, 512 MB memory, 64 processes, and up to 60 seconds per run. Both final runs must be deterministic and satisfy the output gate.
- **House/reference texts:** byte-identical house text shares its rate and cannot enter the playoff or take a prize. Development-only reference text reproduced byte-for-byte or by the same words after case/whitespace normalization takes no prize. None of the supplied JSONs reveals the exact texts, so this work uses an independently written idea rather than attempting a reproduction.

## D. Platform and submission

- Create the public repository after the competition opened (2026-12-09 00:06:14 UTC); include an OSI license (`LICENSE`) and `.makefun/owner.json` with the specified wallet.
- The final artifact is produced by a repository program. The grader sets `MAKEFUN_OUTPUT_DIR`; local runs may use it too, with `/output` as the default. The program must read only its adjacent `noodle.txt`, create the output directory if needed, and write the same UTF-8 bytes without a trailing newline.
- Transcripts of the agent sessions that built the entry are required for a valid submission. The coordinator handles bundling, checking, and submission; this task ends after the repository is pushed.
- `rivals.txt` and the supplied JSONs are research inputs only. The entry text itself must remain one sentence and not reproduce a rival or a hidden house/reference text.

## E. Strategy and final selection

Choose **pan-seared shiitake slices** as the one upgrade. This is a practical grocery ingredient and a single cooking move, scarcely represented in the 123 long titles. Under the judge's priority order, it directly describes a real upgrade, promises a savory restaurant-style payoff, is simple to make at home, uses sensory cues (crackling edges, mahogany caps, woodsy/meaty flavor), and stays focused on one ingredient and its preparation.

Three original candidate sentences (each within the 1–180 character gate):

1. “Sear sliced shiitake until their edges turn crisp and mahogany, then crown the noodles with their deep, woodsy umami and meaty chew.” — 132 characters, 132 UTF-8 bytes.
2. “Pan-fry sliced shiitake until their edges blister and their caps turn mahogany, then lay them over the noodles for a deep, meaty, ramen-shop savor.” — 147 characters, 147 UTF-8 bytes.
3. “Sear shiitake slices until their edges crackle and their caps turn mahogany; pile them on the noodles for a deep, woodsy, meaty ramen-shop finish.” — 146 characters, 146 UTF-8 bytes.

Candidate 3 is selected: it commits to one preparation, gives an audible and visual browning cue, and closes on a specific umami/texture payoff. It avoids the highly repeated egg, chili-crisp, and peanut-butter approaches without depending on hard-to-source ingredients or multiple additions.

**Final sentence:** Sear shiitake slices until their edges crackle and their caps turn mahogany; pile them on the noodles for a deep, woodsy, meaty ramen-shop finish.
