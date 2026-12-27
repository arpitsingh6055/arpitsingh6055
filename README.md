<a href="https://myportfolio-ten-theta-86.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg"><img src="./assets/hero-light.svg" width="100%" alt="Arpit Singh. I build tools that make complex workflows easier to run. 2019 AIT Pune, 2023 Oracle, 2025 own products, 2026 IMT Ghaziabad."></picture></a>

I spent nearly three years at Oracle building the tools that release its banking software. Now I'm studying for a PGDM at IMT Ghaziabad (2026–2028), building products of my own, and heading to TBX (formerly TransBnk) as an incoming intern.

<a href="https://myportfolio-ten-theta-86.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/portfolio-dark.svg"><img src="./assets/buttons/portfolio-light.svg" height="40" alt="Portfolio"></picture></a>
<a href="https://www.linkedin.com/in/arpit45/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/linkedin-dark.svg"><img src="./assets/buttons/linkedin-light.svg" height="40" alt="LinkedIn"></picture></a>
<a href="https://myportfolio-ten-theta-86.vercel.app/assets/Arpit_Singh_CV.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/cv-dark.svg"><img src="./assets/buttons/cv-light.svg" height="40" alt="CV (PDF)"></picture></a>
<a href="mailto:pgp26arpitsingh@imt.ac.in"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/email-dark.svg"><img src="./assets/buttons/email-light.svg" height="40" alt="Email"></picture></a>

## Products I designed and built

### Referral Scout

**A job search is a chain: the job, the right person to ask, the conversation, the next step. Referral Scout keeps that chain in one place, beside LinkedIn.** It is a free browser extension, live on Microsoft Edge Add-ons.

It is built on 18 interviews with MBA students and working professionals. Fifteen of them had lost a contact, a reply or a whole opportunity along the way, and nine kept no record outside LinkedIn. Replies often took more than a week, and by then the context was gone.

<a href="https://referral-scout.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/referral-scout-dark.webp"><img src="./assets/referral-scout-light.webp" width="100%" alt="Referral Scout with sample data: a dashboard of jobs ranked against a CV, and the side panel with a drafted invitation waiting for approval."></picture></a>

| Where a job search breaks | What Referral Scout does |
| :-- | :-- |
| Too many listings, and no sense of which ones fit | Searches LinkedIn and ten other job sites, reads each description against your CV, and says why a job fits |
| You don't know who to ask | Finds recruiters, the hiring team and alumni at the company, and suggests who to contact first |
| Vague requests get ignored | Drafts a short note about this role for this person, for you to edit and approve |
| A reply comes two weeks later, and you have forgotten which job it was about | Keeps people, messages and status on the job's own page, and helps you reply with that context |
| Every application asks for the same details again | Fills LinkedIn Easy Apply and hiring systems such as Workday, Greenhouse and Lever, and asks you when it is unsure |

**The decision that shaped it:** the product does the legwork, and you make the calls. By default, no message goes out until you approve it, and you press Submit on every application. Your CV, jobs and messages are stored in your browser, and the AI runs through your own ChatGPT, Gemini or Claude account.

TypeScript, Manifest V3, Vite, IndexedDB · 1,569 automated tests · [Read the product brief](https://github.com/arpitsingh6055/Referral-Scout/blob/job-search-automation-v2/docs/product-walkthrough.md)

<a href="https://microsoftedge.microsoft.com/addons/detail/referral-scout-jobs-and-/lhfibhgokebhefdagadklckepkbbljhc"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/edge-dark.svg"><img src="./assets/buttons/edge-light.svg" height="40" alt="Get Referral Scout on Microsoft Edge Add-ons"></picture></a>
<a href="https://referral-scout.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/site-dark.svg"><img src="./assets/buttons/site-light.svg" height="40" alt="Referral Scout website"></picture></a>
<a href="https://github.com/arpitsingh6055/Referral-Scout"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/source-dark.svg"><img src="./assets/buttons/source-light.svg" height="40" alt="Referral Scout source code"></picture></a>

### SheCare

**A period tracker for Android that never asks for internet access.** Cycle data is some of the most sensitive data on a phone, so the app is built so that it cannot leave.

<a href="https://arpitsingh6055.github.io/SheCare/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/shecare-dark.webp"><img src="./assets/shecare-light.webp" width="100%" alt="SheCare with synthetic data: Today shows cycle day 16 and the next period in about 14 days, the calendar shows estimated days with dashed rings, and Insights shows average cycle and period length."></picture></a>

- **Private by construction.** Records sit in an AES-256 encrypted database on the phone. There is no account, cloud, advertising or analytics.
- **Honest estimates.** Every date says what it is based on. If your cycles are too irregular for a fair estimate, SheCare gives a range or no date, and tells you why.
- **Discreet.** Optional PIN or biometric lock, neutral notifications, and screens hidden from the app switcher.

Flutter, Dart, SQLCipher, Android Keystore · 110 automated tests in the current source

<a href="https://github.com/arpitsingh6055/SheCare/releases/tag/v0.2.0"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/apk-dark.svg"><img src="./assets/buttons/apk-light.svg" height="40" alt="Download the SheCare preview for Android"></picture></a>
<a href="https://arpitsingh6055.github.io/SheCare/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/site-dark.svg"><img src="./assets/buttons/site-light.svg" height="40" alt="SheCare website"></picture></a>
<a href="https://github.com/arpitsingh6055/SheCare"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/source-dark.svg"><img src="./assets/buttons/source-light.svg" height="40" alt="SheCare source code"></picture></a>

> [!NOTE]
> SheCare is an early preview. It is not clinically validated, and its estimates are not contraception.

### VeilPrompter

**A teleprompter for Windows that stays out of screen shares and recordings.** You read your notes, and your audience sees only your slides.

<a href="https://arpitsingh6055.github.io/TELEPROMPTER/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/veilprompter-dark.webp"><img src="./assets/veilprompter-light.webp" width="100%" alt="VeilPrompter: a script being read in the floating window, with the Hidden state switched on, and the screen for writing a script behind it."></picture></a>

- **Checks itself.** While it is hidden, the app captures the screen and looks for its own window. It shows green only if it is not there.
- **Follows your voice.** The script scrolls as you speak and waits when you go off it. Speech recognition runs on your PC, in English.
- **Works with PowerPoint.** It shows the notes for the slide you are on, without taking the keyboard from your slides.

C++, Win32, Direct2D · no account and no network code

<a href="https://github.com/arpitsingh6055/TELEPROMPTER/releases"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/windows-dark.svg"><img src="./assets/buttons/windows-light.svg" height="40" alt="Download the VeilPrompter preview for Windows"></picture></a>
<a href="https://arpitsingh6055.github.io/TELEPROMPTER/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/site-dark.svg"><img src="./assets/buttons/site-light.svg" height="40" alt="VeilPrompter website"></picture></a>
<a href="https://github.com/arpitsingh6055/TELEPROMPTER"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/source-dark.svg"><img src="./assets/buttons/source-light.svg" height="40" alt="VeilPrompter source code"></picture></a>

> [!NOTE]
> VeilPrompter is a preview and is not signed yet, so Windows may warn you before it runs.

## What I built at Oracle

**Technical Associate Consultant, Oracle Financial Services Software · August 2023 – June 2026**<br>
I worked on FLEXCUBE and OBDX, Oracle's core and digital banking products, where too many release steps waited for someone to do them by hand.

| The problem | What I built | The result |
| :-- | :-- | :-- |
| Deployments needed manual cloud steps | **Digx Deploy**, a self-service platform for OCI with rollback and live health checks | Used by 50+ teams |
| Release status was scattered and updated by hand | **A release-status hub** in Oracle APEX for builds, deployments and jobs | Used by 50+ teams |
| Upgrades meant checking patchsets one by one | **An upgrade-readiness tool** using agentic AI | Built to replace the manual checks |
| Release steps were run by hand | **Zero-touch pipelines** in GitLab CI, Docker and Kubernetes | Releases automated end to end, with quality checks built in |
| Servers had to be patched and hardened | **Patch automation**, critical-CVE fixes and WebLogic hardening | 100% OS and WebLogic patch compliance |

<details>
<summary><b>Earlier internships:</b> AI-Bharata and iDEX, Ministry of Defence</summary>
<br>

**AI-Bharata (AMPIY) · Backend Intern · February – August 2022**
- Designed a serverless KYC workflow that links PAN validation to AWS Lambda and S3 document storage.
- Built authenticated, rate-limited REST APIs for a crypto-trading platform and optimised its SQL for concurrent use.
- Contributed to the AWS infrastructure and CI/CD pipelines for releases on EKS.

**iDEX, Ministry of Defence · Summer Intern · June – July 2021**
- Built a portal that digitised pre-contract approvals for iDEX Open Challenge winners.
- Moved leave requests and approvals into an internal service with auditable records.
- Added Redis caching to speed up applicant lists and dashboards.

</details>

## More projects

- [**PranaTwin-T2D**](https://github.com/arpitsingh6055/PranaTwin_T2D_Project) is a research prototype for the Happiest Health Digital Twin Challenge 2026. It forecasts glucose 15 to 120 minutes ahead from a synthetic health record and a replayed wearable stream. It is not for patient care. *Python, FastAPI, scikit-learn, React*
- [**Kashi toll study**](https://github.com/arpitsingh6055/DAIB_PROJECT) is a group project that asks whether a toll plaza should cut its traffic and revenue targets when a new expressway opens beside it. It compares forecasting models on FASTag data. *Python*
- [**Coursera quiz automation**](https://github.com/arpitsingh6055/coursera-ai-study-assistant) is a Chrome extension that automates Coursera quizzes with ChatGPT, Claude or Gemini, using your own account. *JavaScript*
- [**Pacman Master**](https://packmanmaster.vercel.app/) is a Pac-Man game you can play in the browser. *JavaScript, Canvas*

## The business side

Building for engineering teams made me curious about the decisions around the technology: whose problem gets solved first, and what makes a solution worth paying for. That is why I'm at IMT, with interests in product, marketing and business strategy.

- **Airtel iCreate 2026:** national finalist, Top 15 in the first-year track, with Jayashree Mittal and Srijani Paul
- **Perfetti Van Melle Confy Challenge 4.0:** national semifinalist, Top 100
- **XAT 2026:** 98.15 percentile
- **B.E. in Mechanical Engineering:** Army Institute of Technology, Pune, 2019–2023

## Away from the screen

<img src="./assets/outside.webp" width="100%" alt="Three photos: college friends with their bicycles on the ride from Pune to Shirdi, a hiker on a rocky Himalayan trail, and sunset over Pawna Lake.">

I cycle, trek and swim. My longest ride was 360 km, from Pune to Shirdi and back, in February 2020. The other photos are from a Himalayan trek in May 2025 and Pawna Lake in March 2026.

## Let's talk

If you're working on a fintech or product problem, I'd be glad to hear about it. Write to [pgp26arpitsingh@imt.ac.in](mailto:pgp26arpitsingh@imt.ac.in) or find me on [LinkedIn](https://www.linkedin.com/in/arpit45/).
