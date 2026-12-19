<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg"/>
  <img src="./assets/header-light.svg" width="100%" alt="Priyanshu Sharan. Computer Science at BMS College of Engineering, class of 2028. AI agents, ML models and mobile apps. 6 awards in 2026, 10 live demos, 27 public repos. Open to software engineering and machine learning internships."/>
</picture>

<br/>

I build software end to end and then measure it. This year that meant training a 42M-parameter language model from scratch on free GPUs, writing a firewall that stops AI agents from obeying orders hidden in emails, and shipping a Flutter ride-sharing app with live GPS tracking. Six awards along the way, including 2nd place in a national NLP hackathon and Best UI/UX at Hacktoberfest Hackday 26.

I'm looking for **software engineering or machine learning internships**. The quickest way to reach me is [LinkedIn](https://www.linkedin.com/in/priyanshusharan).

[LinkedIn](https://www.linkedin.com/in/priyanshusharan) &nbsp;·&nbsp; [All repositories](https://github.com/priyanshusharan-cmd?tab=repositories) &nbsp;·&nbsp; Bengaluru and Delhi, India

<br/>

## Awards, 2026

| | Award | Event | For |
|:--|:--|:--|:--|
| **2nd** | Runner-up, NLP track | [Anveshan Data Sprint 2.0](https://www.kaggle.com/competitions/anveshan-data-sprint-2-nlp), NIE Mysuru · Nov | [Hindi and Hinglish intent classifier](https://github.com/priyanshusharan-cmd/data-sprint-2026) |
| **1st** | Top Game Creator | Google Student Ambassador Program, *Game On* · Nov | *75%: The Attendance Run*, a mobile game pitch |
| **Best UI/UX** | Best UI/UX Team | Hacktoberfest Hackday 26, RV University × MLH · Oct | [Ridify](https://github.com/priyanshusharan-cmd/ridify) |
| **3rd** | Third place | Hacktoberfest Hack Day, BMSCE IEEE Computer Society × MLH · Oct | [CampusIQ](https://github.com/priyanshusharan-cmd/campusiq) |
| **Bronze** | Rank 349 of 3,062 (top 12%) | HackerRank Orchestrate · Sep | [AffordAI](https://github.com/priyanshusharan-cmd/afford-ai) |
| **Champion** | Build Night Champion | Google Student Ambassador Program, *Fund My Crazy* · Aug | A robotic EV-charger concept |

<br/>

## Selected work

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/priyanshusharan-cmd/ridify"><img src="./assets/work/ridify.jpg" alt="Ridify screens: the rider's live ride map, the driver's ride group with passengers, and the location picker" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/ridify">Ridify</a></h3>
<b>Best UI/UX, Hacktoberfest Hackday 26</b> · 70 stars<br/>
Ride-sharing for people already making the trip. Drivers offer empty seats, riders book them and pay only for the part they ride. GPS streams over WebSockets, everyone in the car shares a chat, and an admin panel handles KYC. One codebase for Android, iOS and the web.
<br/><br/>
<sub>Flutter · Node.js · Express · Socket.IO · MongoDB</sub><br/>
<a href="https://ridify.onrender.com">Open the app</a> · <a href="https://github.com/priyanshusharan-cmd/ridify">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/priyanshusharan-cmd/campusiq"><img src="./assets/work/campusiq.jpg" alt="CampusIQ screens: the home dashboard, the CGPA tracker and the weekly timetable" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/campusiq">CampusIQ</a></h3>
<b>3rd place, Hacktoberfest Hack Day</b> · 46 stars<br/>
Timetable, attendance and SGPA/CGPA in one app. Photograph a timetable or a marksheet and Gemma 4 turns it into data, in the cloud or on your own Mac through Ollama. There's no backend and no account, so your records stay on your phone.
<br/><br/>
<sub>React Native · Expo · TypeScript · Gemma 4 · Ollama</sub><br/>
<a href="https://priyanshusharan-cmd.github.io/campusiq/">Open the web app</a> · <a href="https://github.com/priyanshusharan-cmd/campusiq/releases/latest">Android and iOS builds</a> · <a href="https://github.com/priyanshusharan-cmd/campusiq">Code</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/priyanshusharan-cmd/warden"><img src="./assets/work/warden.jpg" alt="Warden demo: a poisoned invoice email asks the agent to send an API key; the agent without Warden leaks it, the agent with Warden blocks both calls" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/warden">Warden</a></h3>
<b>A firewall for AI agents</b><br/>
An agent can't tell an order it read from an order you gave. Warden sits between the agent and its tools and asks where each address, file or secret came from. If it traces back to an email or web page rather than to you, the call is blocked, with the exact line as proof. 21 attacks across 17 categories stopped, 0 false positives on normal tasks.
<br/><br/>
<sub>Python (standard library only) · MCP · 73 tests</sub><br/>
<a href="https://github.com/priyanshusharan-cmd/warden">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/priyanshusharan-cmd/babygpt"><img src="./assets/work/babygpt.jpg" alt="BabyGPT training curve: train and validation cross-entropy loss falling from about 10.5 to 3.6 over 14,000 steps" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/babygpt">BabyGPT</a></h3>
<b>A language model trained from scratch</b><br/>
A 42M-parameter GPT with my own byte-level BPE tokenizer, pretrained on Wikipedia and FineWeb-Edu, then fine-tuned for chat, maths and a Wikipedia search tool. A KV-cache engine I wrote makes generation 3.4 to 8.3× faster. No outside AI API anywhere. The curve above is real: 917M tokens on a free T4 GPU.
<br/><br/>
<sub>Python · PyTorch · FastAPI · Docker</sub><br/>
<a href="https://github.com/priyanshusharan-cmd/babygpt/releases/latest">Latest release</a> · <a href="https://github.com/priyanshusharan-cmd/babygpt">Code</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://blackout-arena-simulator.onrender.com"><img src="./assets/work/blackout-arena.jpg" alt="Blackout Arena dashboard: four utility agents share 96 MW while their negotiation chat scrolls on the right" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/blackout-arena">Blackout Arena</a></h3>
<b>Build Beyond '26, 24-hour hackathon · team lead</b><br/>
A storm cuts a city's power. Four agents, one each for the hospital, water, telecom and emergency services, bid and trade for what's left every simulated minute. A ledger keeps the grid from ever overloading: 0 violations in 1,000 fuzzed runs. Across 20 disasters it did 19× less damage than a greedy split. No LLM makes any decision.
<br/><br/>
<sub>Python · FastAPI · WebSockets · React · 132 tests</sub><br/>
<a href="https://blackout-arena-simulator.onrender.com">Open the simulator</a> · <a href="https://github.com/priyanshusharan-cmd/blackout-arena">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://priyanshusharan-cmd.github.io/drift-earth-trend-atlas/"><img src="./assets/work/drift.jpg" alt="Drift atlas: a world map of surface temperature trend per decade, with the Arctic selected and its time series on the right" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/drift-earth-trend-atlas">Drift</a></h3>
<b>NASA Space Apps Challenge 2026</b><br/>
An atlas of how Earth's climate is changing. Pick a NASA variable, a season and a window of years, and Drift runs a Sen's slope trend and a Mann-Kendall significance test on about 16,000 grid cells, in the browser, with false-discovery-rate control so noise fades out.
<br/><br/>
<sub>JavaScript · Web Workers · Python data pipeline · NASA GISTEMP, GPCP, POWER</sub><br/>
<a href="https://priyanshusharan-cmd.github.io/drift-earth-trend-atlas/">Open the atlas</a> · <a href="https://github.com/priyanshusharan-cmd/drift-earth-trend-atlas">Code</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://priyanshusharan-cmd.github.io/citymesh/"><img src="./assets/work/citymesh.jpg" alt="CityMesh: a 3D city block with its sensor network drawn over the streets and the control panel on the left" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/citymesh">CityMesh</a></h3>
<b>Hacker Town 2026</b><br/>
A 3D simulator for city sensor networks that repair themselves. Break a parking or water sensor and watch its report switch to a backup route. With 20% of sensors failed, 80% are still heard, against 49% for a plain network.
<br/><br/>
<sub>TypeScript · React 19 · Three.js · Vite</sub><br/>
<a href="https://priyanshusharan-cmd.github.io/citymesh/">Open the simulator</a> · <a href="https://github.com/priyanshusharan-cmd/citymesh">Code</a>
</td>
<td width="50%" valign="top">
<a href="https://celestia-website.onrender.com"><img src="./assets/work/celestia.jpg" alt="Celestia: the five Lagrange points of a two-body system on a potential map, with an unstable L1 orbit" width="100%"/></a>
<h3><a href="https://github.com/priyanshusharan-cmd/celestia">Celestia</a></h3>
<b>An orbital mechanics lab</b><br/>
Pick two bodies, solve for all five Lagrange points, nudge a satellite and see whether it stays or escapes. The integration runs on REBOUND's IAS15 and renders in 2D, 3D and as a Manim video.
<br/><br/>
<sub>Python · NumPy · SciPy · REBOUND · Streamlit · Manim · Docker</sub><br/>
<a href="https://celestia-website.onrender.com">Open the lab</a> · <a href="https://github.com/priyanshusharan-cmd/celestia">Code</a>
</td>
</tr>
</table>

<br/>

## More projects

| Project | What it is | Built with |
|:--|:--|:--|
| [Hinglish intent classifier](https://github.com/priyanshusharan-cmd/data-sprint-2026) | 2nd place at Data Sprint 2.0. HingRoBERTa plus TF-IDF, public macro-F1 0.868, about 19 ms a query on a laptop CPU. Built with [@arsh1255](https://github.com/arsh1255). | Python, PyTorch, Transformers |
| [Amazon ML Challenge 2026](https://github.com/priyanshusharan-cmd/amazon-ml-challenge-2026) | Matches 1.7M businesses against 10M noisy records in three countries and four scripts. Leaderboard F0.5 0.970, up from 0.871. | LightGBM, PyTorch, Polars |
| [Doctor Dev](https://github.com/priyanshusharan-cmd/doctor-dev) | Scans a repository for untested code, configuration drift and release risks, then ranks what to fix. IBM Bob Hackathon. [Live](https://doctor-dev.onrender.com) | TypeScript, React, Express |
| [AffordAI](https://github.com/priyanshusharan-cmd/afford-ai) | Answers "can I afford this?" by simulating 90 days of cash flow. HackerRank Orchestrate bronze. | Python, Gemini |
| [Polaris](https://github.com/priyanshusharan-cmd/polaris) | Outreach portal for India's polar research centre, for Smart India Hackathon problem SIH26063. [Live](https://priyanshusharan-cmd.github.io/polaris/) | Next.js, React Three Fiber |
| [Astral Dust](https://github.com/priyanshusharan-cmd/astral-dust) | 3,200 particles you bend with your hands through the webcam. [Live](https://astral-dust.onrender.com) | Three.js, MediaPipe |
| [HealthBridge](https://github.com/priyanshusharan-cmd/health-bridge) | Patient intake to clinician-reviewed visit brief, every line linked to its source record. | FastAPI, React, MongoDB |
| [TeamCodeLocked](https://github.com/priyanshusharan-cmd/team-codelocked) | Website of BMSCE's tech club, which I'm on the technical team of. [Live](https://priyanshusharan-cmd.github.io/team-codelocked/) | Astro |

Coursework lives in its own repos: [algorithms](https://github.com/priyanshusharan-cmd/algorithm-design), [operating systems](https://github.com/priyanshusharan-cmd/operating-system), [computer networks](https://github.com/priyanshusharan-cmd/computer-networks), [AI](https://github.com/priyanshusharan-cmd/artificial-intelligence), [bio-inspired algorithms](https://github.com/priyanshusharan-cmd/bio-inspired-system), [Java](https://github.com/priyanshusharan-cmd/java) and [LeetCode](https://github.com/priyanshusharan-cmd/leetcode-solutions).

<br/>

## What I work with

**Languages** &nbsp; Python, TypeScript, JavaScript, Dart, C, C++, Java<br/>
**Machine learning** &nbsp; PyTorch, Hugging Face Transformers, LightGBM, Polars, NumPy, SciPy<br/>
**Mobile and web** &nbsp; Flutter, React Native, Expo, React, Next.js, Three.js, Astro, Tailwind<br/>
**Backend** &nbsp; Node.js, Express, FastAPI, Socket.IO, MongoDB, SQLite<br/>
**Tools** &nbsp; Git, GitHub Actions, Docker, Render, Figma

<br/>

## Outside class

- Technical team, **TeamCodeLocked** (BMSCE's tech club), since October 2026
- Member of **IEEE BMSCE** and **Google Developer Groups on Campus BMSCE**
- Contributor, **Social Winter of Code**
- **NPTEL Elite**, IIT Kharagpur: Soft Skill Development (88%) and Ethics in Engineering Practice (81%)
- **IBM SkillsBuild**: Artificial Intelligence Fundamentals
