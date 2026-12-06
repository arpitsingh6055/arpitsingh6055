<p align="center">
<a href="https://myportfolio-ten-theta-86.vercel.app/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img src="./assets/hero-light.svg" width="100%" alt="Arpit Singh. Mechanical engineer, ex-Oracle, PGDM 2028 at IMT Ghaziabad. I build tools that make complex workflows easier to run. Timeline: 2019 Pune, 2023 Oracle, 2025 independent builds, 2026 IMT.">
  </picture>
</a>
</p>

<p align="center">
  <a href="https://myportfolio-ten-theta-86.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/portfolio-dark.svg"><img src="./assets/buttons/portfolio-light.svg" height="40" alt="Portfolio"></picture></a>&nbsp;
  <a href="https://www.linkedin.com/in/arpit45/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/linkedin-dark.svg"><img src="./assets/buttons/linkedin-light.svg" height="40" alt="LinkedIn"></picture></a>&nbsp;
  <a href="https://myportfolio-ten-theta-86.vercel.app/assets/Arpit_Singh_CV.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/cv-dark.svg"><img src="./assets/buttons/cv-light.svg" height="40" alt="CV (PDF)"></picture></a>&nbsp;
  <a href="mailto:pgp26arpitsingh@imt.ac.in"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/email-dark.svg"><img src="./assets/buttons/email-light.svg" height="40" alt="Email"></picture></a>&nbsp;
  <a href="https://leetcode.com/arpit/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/leetcode-dark.svg"><img src="./assets/buttons/leetcode-light.svg" height="40" alt="LeetCode"></picture></a>
</p>

<p align="center">
  <b>Now:</b> PGDM (Core) at IMT Ghaziabad, 2026–2028 &nbsp;·&nbsp; Incoming intern at TBX (formerly TransBnk) &nbsp;·&nbsp; Building <a href="#referral-scout">Referral Scout</a> and <a href="#shecare">SheCare</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/numbers-dark.svg">
  <img src="./assets/numbers-light.svg" width="100%" alt="50+ teams on the release hub I built at Oracle. 100% OS and WebLogic patch compliance. 2 products of my own, one live on Edge Add-ons. 360 km: Pune to Shirdi and back, by bicycle.">
</picture>

## At Oracle, I built the tools that release banking software

From August 2023 to June 2026 I was a Technical Associate Consultant at Oracle Financial Services Software, working on FLEXCUBE and OBDX, Oracle's core and digital banking products. A release meant builds, quality checks, deployments and status updates across onsite and offshore teams, and too many of those steps waited on someone doing them by hand. My work was to take those steps off people's plates.

<details open>
<summary><b>Oracle Financial Services Software</b> · Technical Associate Consultant · Aug 2023 – Jun 2026</summary>
<br>

- **Self-service deployment.** Gathered the release team's requirements and built **Digx Deploy**, a self-service OCI deployment platform for 50+ engineers, with rollback and live health monitoring.
- **One place for release status.** Built an **Oracle APEX release-status hub** used by 50+ teams, consolidating builds, deployments and job tracking so status no longer had to be updated by hand.
- **Upgrades without trial and error.** Developed an agentic-AI upgrade-readiness tool that replaces manual patchset checks during banking-software upgrades.
- **Zero-touch pipelines.** Automated end-to-end core-banking release workflows with GitLab CI, Docker and Kubernetes, with quality gates built in.
- **Status that sends itself.** Turned Jenkins and GitHub events into automated release updates for onsite and offshore stakeholders.
- **Risk.** Patch automation, critical-CVE remediation and WebLogic hardening brought managed servers to **100% OS and WebLogic patch compliance**.

</details>

<details>
<summary><b>AI-Bharata (AMPIY)</b> · Backend Intern · Feb – Aug 2022</summary>
<br>

- Designed a serverless KYC workflow linking PAN validation to AWS Lambda and S3 document storage.
- Built authenticated, rate-limited REST APIs for a crypto-trading platform and optimised SQL for concurrent workloads.
- Contributed to AWS deployment infrastructure and CI/CD pipelines for releases on EKS.

</details>

<details>
<summary><b>iDEX, Ministry of Defence</b> · Summer Intern · Jun – Jul 2021</summary>
<br>

- Built a central portal that digitised pre-contract approval workflows for iDEX Open Challenge winners.
- Digitised leave requests and approvals into an internal service with auditable records.
- Added Redis caching to speed up applicant lists and dashboards.

</details>

## Two products I designed, built and shipped on my own

Both start from the same rule: automate the tedious steps, and leave every consequential decision with the person using it.

<a id="referral-scout"></a>
### Referral Scout · job search and referrals in one browser side panel (Chrome & Edge)

<a href="https://microsoftedge.microsoft.com/addons/detail/referral-scout-jobs-and-/lhfibhgokebhefdagadklckepkbbljhc">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/referral-scout-dark.webp">
    <img src="./assets/referral-scout-light.webp" width="100%" alt="Three Referral Scout screens: the Home screen with a four-step flow (find jobs, choose, find people, reach out), the Jobs pipeline showing asked, accepted, replied and referred counts per company, and a live LinkedIn search in dark mode.">
  </picture>
</a>

Finding a relevant job, finding someone there who can refer you and writing to them are usually three separate chores. Referral Scout does them in one place: it ranks LinkedIn jobs against your CV and profile, finds people at each company whose referral counts, and drafts the messages for you to approve.

- **Applications filled, not sent for you.** Fills LinkedIn Easy Apply and 27 ATS platforms, including Workday, Greenhouse, Lever, iCIMS and Naukri. By default it stops at the final review and you press Submit.
- **Slow on purpose.** By default every message waits for your approval and invitations are capped at 30 a day and 80 a week. A sign-in page or security check pauses everything until you deal with it.
- **Your data stays in your browser.** Profile, CV, jobs, people and messages are stored locally; prompts go to your own ChatGPT account.

**Stack** TypeScript · Manifest V3 · Vite · Zod · Vitest · IndexedDB<br>
**Tests** 869 across 55 files

<p>
  <a href="https://microsoftedge.microsoft.com/addons/detail/referral-scout-jobs-and-/lhfibhgokebhefdagadklckepkbbljhc"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/edge-dark.svg"><img src="./assets/buttons/edge-light.svg" height="40" alt="Get it on Microsoft Edge Add-ons"></picture></a>&nbsp;
  <a href="https://referral-scout.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/site-dark.svg"><img src="./assets/buttons/site-light.svg" height="40" alt="Referral Scout website"></picture></a>&nbsp;
  <a href="https://github.com/arpitsingh6055/Referral-Scout/tree/job-search-pipeline"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/source-dark.svg"><img src="./assets/buttons/source-light.svg" height="40" alt="Referral Scout source code"></picture></a>
  &nbsp;&nbsp;<img src="https://img.shields.io/website?url=https%3A%2F%2Freferral-scout.vercel.app&style=flat-square&label=site&up_message=online&down_message=offline&labelColor=161a17&up_color=3f8f5a&down_color=b23b3b" alt="Referral Scout site status" align="center">
</p>

<a id="shecare"></a>
### SheCare · a cycle tracker that never asks for internet access

<a href="https://arpitsingh6055.github.io/SheCare/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/shecare-dark.webp">
    <img src="./assets/shecare-light.webp" width="100%" alt="Three SheCare screens with synthetic data: Today showing cycle day 16 and the next period in about 14 days, based on the last 3 cycles; a December calendar with logged and dashed estimated days; and Insights with average cycle and period length.">
  </picture>
</a>

Cycle data is among the most sensitive data a phone holds, and most trackers keep it on a server behind an account. SheCare starts from the opposite rule: the data never needs to leave the phone, so the app is built so that it cannot.

- **Encrypted and offline by construction.** Records live in an AES-256 SQLCipher database with Keystore-backed key storage. The release APK requests no internet permission: no account, no cloud, no ads, no analytics.
- **Honest estimates.** Every date is labelled as an estimate and says what it is based on. When cycle history is too irregular, SheCare shows a range or no date, with the reason.
- **Built for discretion.** Optional PIN or biometric lock, screens hidden from the app switcher, encrypted backup with a separate recovery key.

**Stack** Flutter · Dart · SQLCipher · Android Keystore<br>
**Tests** 86 unit and widget tests passing

> [!IMPORTANT]
> SheCare is an MVP. It is not clinically validated, and its estimates are not contraception.

<p>
  <a href="https://github.com/arpitsingh6055/SheCare/releases/download/v0.2.0/app-arm64-v8a-release.apk"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/apk-dark.svg"><img src="./assets/buttons/apk-light.svg" height="40" alt="Download the SheCare APK, v0.2.0, for Android"></picture></a>&nbsp;
  <a href="https://arpitsingh6055.github.io/SheCare/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/site-dark.svg"><img src="./assets/buttons/site-light.svg" height="40" alt="SheCare website"></picture></a>&nbsp;
  <a href="https://github.com/arpitsingh6055/SheCare"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/source-dark.svg"><img src="./assets/buttons/source-light.svg" height="40" alt="SheCare source code"></picture></a>
  &nbsp;&nbsp;<img src="https://img.shields.io/github/v/release/arpitsingh6055/SheCare?include_prereleases&style=flat-square&labelColor=161a17&color=f0a944" alt="Latest SheCare release" align="center">
  <img src="https://img.shields.io/github/last-commit/arpitsingh6055/SheCare?style=flat-square&labelColor=161a17&color=f0a944" alt="Last commit to SheCare" align="center">
</p>

### Also on GitHub

| Project | What it is | Built with |
| :-- | :-- | :-- |
| [**Pacman Master**](https://packmanmaster.vercel.app/) | A browser Pac-Man with keyboard controls, two chasing ghosts, power dots and collision detection. | JavaScript, HTML5 Canvas |
| [**PranaTwin-T2D**](https://github.com/arpitsingh6055/PranaTwin_T2D_Project) | A research proof of concept for the Happiest Health Digital Twin Challenge 2026: a clinician-facing glucose-forecast "digital twin" that fuses a synthetic health record with a replayed wearable stream. Synthetic data only; not for patient care. | FastAPI, scikit-learn, React, WebSockets |
| [**MY_PORTFOLIO**](https://github.com/arpitsingh6055/MY_PORTFOLIO) | The source of my [portfolio site](https://myportfolio-ten-theta-86.vercel.app/), which tells the longer story with photos. | HTML, CSS, JavaScript on Vercel |

## Tools, and where I actually used them

| Area | Tools | Used at |
| :-- | :-- | :-- |
| Cloud and delivery | OCI · AWS (Lambda, S3, EKS) · Docker · Kubernetes · GitLab CI · Jenkins | Oracle, AI-Bharata |
| Oracle stack | Oracle APEX · WebLogic · FLEXCUBE · OBDX | Oracle |
| Backend | Node.js · REST APIs · SQL · Redis | AI-Bharata, iDEX |
| Products | TypeScript · Manifest V3 · Vite · Zod · Vitest · Flutter · Dart · SQLCipher | Referral Scout, SheCare |
| Python and data | FastAPI · scikit-learn · pytest | PranaTwin-T2D |
| Product work | Requirement gathering · workflow mapping · stakeholder alignment · platform adoption | Oracle |

## At IMT Ghaziabad, I'm studying the business side of technology

At Oracle I built systems for engineering and release teams, and it made me curious about the decisions around them: whose problems get prioritised, how a solution is judged, and what makes it worth paying for. I'm now doing a PGDM (Core) at IMT Ghaziabad, with interests in marketing, product and business strategy.

- **Airtel iCreate 2026:** Top 15, national finalist (first-year track), with Jayashree Mittal and Srijani Paul
- **Perfetti Van Melle Confy Challenge 4.0:** Top 100, national semifinalist
- **XAT 2026:** 98.15 percentile

**Before IMT:** B.E. Mechanical Engineering, Army Institute of Technology, Pune (SPPU), 2019–2023.

## Outside work, I cycle, trek and swim

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/outside-dark.webp">
  <img src="./assets/outside-light.webp" width="100%" alt="Three photos: about a dozen college friends with their bicycles on the 360 km Pune to Shirdi round trip in February 2020; a hiker on a rocky Himalayan trail in May 2025; and the sun setting over Pawna Lake in March 2026.">
</picture>

The longest ride so far was Pune to Shirdi and back with friends from AIT: 180 km out, 180 km home. I've trekked from Visapur Fort to the Himalayas, and I keep going back to Pawna Lake to swim.

<br>

<div align="center">

### Working on a fintech or product problem? I'd be glad to hear about it.

<a href="mailto:pgp26arpitsingh@imt.ac.in"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/email-dark.svg"><img src="./assets/buttons/email-light.svg" height="40" alt="Email"></picture></a>&nbsp;
<a href="https://www.linkedin.com/in/arpit45/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/linkedin-dark.svg"><img src="./assets/buttons/linkedin-light.svg" height="40" alt="LinkedIn"></picture></a>&nbsp;
<a href="https://myportfolio-ten-theta-86.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/buttons/portfolio-dark.svg"><img src="./assets/buttons/portfolio-light.svg" height="40" alt="Portfolio"></picture></a>

</div>
