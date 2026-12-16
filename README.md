# Python Playground — Yunus Emre Güneş

Industrial Engineering student at Boğaziçi University. This repo collects the small Python projects, simulations and automation scripts I built over the years, from quick probability experiments to Selenium bots that saved me hours.

## Simulations
| File | What it does |
|---|---|
| [`simulations/monty_hall.py`](simulations/monty_hall.py) | Plays the Monty Hall game 10,000 times and shows that switching doors wins ~66% of the time. |
| [`simulations/birthday_paradox.py`](simulations/birthday_paradox.py) | Monte Carlo estimate of the probability that two people in a group share a birthday. |
| [`simulations/ie306_nhpp_thinning.ipynb`](simulations/ie306_nhpp_thinning.ipynb) | IE 306 (Systems Simulation): generates a non-stationary Poisson arrival process with the thinning method and checks hourly arrivals against λ(t). |

## Automation
| Folder | What it does |
|---|---|
| [`automation/osym_archive_bot`](automation/osym_archive_bot) | Selenium bots that crawled ÖSYM's question archive in parallel, skipped already-found IDs, saved valid links and categorized questions by subject. |
| [`automation/360kule_table_watcher`](automation/360kule_table_watcher) | Headless Selenium watcher for a restaurant's reservation page that sends a phone notification (Pushbullet) when a table opens up. |
| [`automation/itu_course_enroll`](automation/itu_course_enroll) | ITU course registration bot: posts the chosen CRNs to the registration API the moment enrollment opens, so it can run on a schedule. |
| [`automation/instagram_followers`](automation/instagram_followers) | Scrapes my own followers / following lists and uses set operations to find who doesn't follow back. |

## Data
| File | What it does |
|---|---|
| [`data/feature_prioritization`](data/feature_prioritization) | Feature prioritization score for a banking app homepage redesign, the method from my QNB CX/UX internship rebuilt on **synthetic data**: exponential normalization of clicks, unique users and clicks per user, ranked into homepage tiers per segment. |
| [`data/pdf_wage_parser.py`](data/pdf_wage_parser.py) | Reads a folder of job-offer PDFs and extracts wage lines above a threshold. |
| [`data/fx_rate.py`](data/fx_rate.py) | Pulls live exchange rates from the Fixer API and prints USD/TRY. |

## Coursework (CMPE 150)
| File | What it does |
|---|---|
| [`coursework/cmpe150_hw1_library_system.py`](coursework/cmpe150_hw1_library_system.py) | Command-line library system: add, list, lend and return books. |
| [`coursework/cmpe150_hw2_blackjack.py`](coursework/cmpe150_hw2_blackjack.py) | Blackjack game built on a generator-based card deck. |

## Running
```bash
pip install -r requirements.txt
```
Scripts that log in somewhere read credentials from environment variables (`OSYM_TC`, `OSYM_PASSWORD`, `IG_USERNAME`, `IG_PASSWORD`, `PUSHBULLET_API_KEY`, `FIXER_API_KEY`). Nothing secret is stored in the code.

Note: most automation scripts are older (2021–2023) and use the Selenium 3 API, so some selectors no longer match the live sites.
