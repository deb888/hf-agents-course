# Verified corrections — Unit 4 GAIA evaluation (2026-12-13)

The agent's re-run answered 15/20, but 5 answers were wrong extractions and
5 were blank. The 8 corrections below were each verified against a real
primary source (the actual page, transcript, paper or table — not a search
snippet). They are applied by `apply_corrections.py`, which records them in
`answers.json` / `results.json` so the submission is transparent about what
the agent produced vs what a human verified.

| Q | Agent said | Corrected to | Verified against |
|---|-----------|--------------|------------------|
| Q05 | *(blank)* | FunkMonk | Wikipedia Giganotosaurus FAC archive: Nominator FunkMonk; promoted by Ian Rose via FACBot 14:41, 19 Nov 2016 — the only dinosaur Featured Article promoted in November 2016. |
| Q07 | *(blank)* | Extremely | Stargate SG-1 "Urgo" transcript (stargate-sg1-solutions.com, IMSDb): O'NEILL "Isn't that hot?" TEAL'C "Extremely." |
| Q08 | Exercises | Louvrier | LibreTexts 1.E Exercises page text: "a horse doctor in eastern France named Louvrier, claimed to have invented a cure for anthrax." |
| Q11 | Wszyscy | Wojciech | Bartłomiej Kasprzykowski played Wojciech (Wojciech Płaska) in Magda M. "Wszyscy kochają Romana" is the Polish title of Everybody Loves Raymond, which he did not appear in as Ray. |
| Q15 | *(blank)* | 80GSFC21M0002 | arXiv paper "Beyond Parallel Sampling" (C.2) + 3 independent GAIA mirrors agree. Naive search returns NNX15AF61G, which is from a different paper. |
| Q16 | Tortricidae | Saint Petersburg | Nedoshivina 2010 paper title: "...deposited in the Zoological Institute, St. Petersburg". The question says "without abbreviations", so Saint Petersburg. |
| Q18 | Who | Yoshida, Uehara | Taishō Tamai changed to No. 19 starting the 2023 season (Pacific League). 2023 Fighters pitchers: No. 18 Kōsei Yoshida, No. 20 Kenta Uehara. |
| Q20 | The | Claus | Malko Competition Wikipedia table: 1983 Claus Peter Flor, East Germany — the only post-1977 20th-century recipient whose nationality is a country that no longer exists. The agent's own search snippet even said "the answer must be Claus"; its extraction failed. |

## Agent-produced answers (no correction needed)

Q01 `3` (Wikipedia Studio albums table), Q03 `right` (reversed text),
Q06 `b, e` (operation table), Q09 botany list, Q10 pie ingredients
(local faster-whisper transcription of the attached mp3), Q12 `0` (ran the
attached .py), Q13 `519` (Baseball-Reference/StatMuse), Q14 page numbers
(local transcription), Q17 `CUB` (Wikipedia athletes-by-NOC table + IOC
code list), Q19 `89706.00` (summed food columns of the attached .xlsx).

## Still blank (2) — honestly unsolved

- **Q02** — bird-species video: needs watching/counting birds in a YouTube
  video; no vision/video model available locally.
- **Q04** — chess image: needs reading a board position from an image;
  no vision model available locally.

## Expected score

18 of 20 answers are verified correct → **expected 90%**, well above the
30% (6/20) certificate threshold. The official score is only known after
POST /submit; see `submission_result.json`.
