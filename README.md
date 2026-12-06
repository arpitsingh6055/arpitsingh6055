<!-- ===================== HERO ===================== -->
<div align="center">

<img src="./assets/hero-banner.svg" width="100%" alt="Arpit Singh — Product thinking, engineering, workflow systems" />

<br/>

<img src="./assets/intro-loop.gif" width="760" alt="Building workflow-first products. Engineering reliable systems. Designing human-controlled AI workflows. Connecting technical execution to user value." />

<p>
  <a href="https://www.linkedin.com/in/arpit45/"><img src="./assets/badges/linkedin.svg" alt="LinkedIn — Let's connect" /></a>
  <a href="https://github.com/arpitsingh6055"><img src="./assets/badges/github.svg" alt="GitHub — Explore my work" /></a>
  <a href="https://myportfolio-arpit-9005.vercel.app/"><img src="./assets/badges/portfolio.svg" alt="Portfolio — View my work" /></a>
  <a href="https://leetcode.com/arpit/"><img src="./assets/badges/leetcode.svg" alt="LeetCode — Problem solving" /></a>
</p>

</div>

---

## `01` · The short version

I build software that makes **complex workflows easier to run**—from release automation in enterprise banking to independent products for everyday tasks. At **Oracle Financial Services**, I worked on deployment tooling, release visibility, upgrade-readiness automation, and operational security for core and digital banking products.

Alongside that work, I’ve built **Referral Scout**, a local-first job-search and referral assistant, and **SheCare**, an offline-first cycle-tracking Android MVP. Both explore the same question: how can a multi-step task become simpler without taking control away from the person using it?

I’m pursuing a **PGDM (Core) at IMT Ghaziabad (2026–2028)**, with interests in product development, applied AI, and business strategy.

> **What I care about:** making complex workflows simpler to use, operate, and trust.

<div align="center">
  <img src="./assets/three-pillars.svg" width="100%" alt="Three focus areas: product thinking, AI and automation, and engineering." />
</div>

## `02` · The perspective I bring

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧠 Product &amp; workflow design</h3>
      <ul>
        <li>Translate recurring user and operational problems into usable workflows</li>
        <li>Map steps, hand-offs, approvals, and exception paths</li>
        <li>Design for clear status, user control, and task completion</li>
        <li>Balance usefulness with technical and operational constraints</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🤖 AI &amp; intelligent automation</h3>
      <ul>
        <li>Apply AI to bounded tasks such as readiness checks, matching, and drafting</li>
        <li>Keep human review around uncertain or consequential actions</li>
        <li>Design explicit handling for logins, missing data, and failed steps</li>
        <li>Evaluate the workflow—not just whether a model responds</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>⚙️ Backend &amp; cloud engineering</h3>
      <ul>
        <li>Node.js services, REST APIs, and asynchronous workflows</li>
        <li>OCI and AWS infrastructure, containers, and Kubernetes</li>
        <li>CI/CD pipelines and deployment automation</li>
        <li>Release visibility, monitoring, and rollback workflows</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔐 Reliability, privacy &amp; quality</h3>
      <ul>
        <li>Patch automation, critical-CVE remediation, and hardening</li>
        <li>Operational reliability across managed environments</li>
        <li>Encrypted on-device storage and privacy-conscious design</li>
        <li>Testable logic, recoverable workflows, and explicit limitations</li>
      </ul>
    </td>
  </tr>
</table>

## `03` · Engineering, in the real world

<details open>
<summary><b>Oracle Financial Services Software · Technical Associate Consultant</b> <sub>— Core &amp; digital banking · August 2023–June 2026</sub></summary>
<br/>

- Built **Digx Deploy**, a self-service OCI deployment platform for **50+ engineers**, with rollback and live health monitoring.
- Developed an **Oracle APEX release-status hub** that consolidated build, deployment, and job tracking for **50+ teams**.
- Automated core-banking release workflows through zero-touch GitLab CI pipelines using Docker and Kubernetes, with quality checks built in.
- Developed an **agentic-AI upgrade-readiness tool** to replace manual patchset checks and reduce trial-and-error during banking-software upgrades.
- Contributed to **100% OS and WebLogic patch compliance** across managed servers through patch automation, critical-CVE remediation, and security hardening.
- Turned Jenkins and GitHub events into automated release-status updates for onsite and offshore teams.

</details>

<details>
<summary><b>AI-Bharata (AMPIY) · Backend Intern</b> <sub>— Backend &amp; AWS · February–August 2022</sub></summary>
<br/>

- Built authenticated, rate-limited REST APIs for a cryptocurrency trading platform and optimised SQL queries for concurrent workloads.
- Developed a serverless KYC workflow using AWS Lambda and Amazon S3.
- Contributed to AWS deployment infrastructure and CI/CD pipelines for releases on Amazon EKS.

</details>

<details>
<summary><b>iDEX, Ministry of Defence · Summer Intern</b> <sub>— Digital workflow development · June–July 2021</sub></summary>
<br/>

- Built a central portal to digitise pre-contract approval workflows for iDEX Open Challenge winners.
- Developed an internal leave-request service with auditable request and approval records.
- Added Redis caching to applicant lists and dashboards.

</details>

## `04` · Selected builds

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🔎 Referral Scout</h3>
      <p><b>Chrome &amp; Edge extension · Available on Microsoft Edge Add-ons</b></p>
      <p>A local-first assistant for CV-ranked job discovery, company prioritisation, referrer research, and human-in-the-loop application autofill.</p>
      <p><sub><b>Workflow:</b> Profile &amp; CV → job fit → company and people research → user-approved outreach or application.</sub></p>
      <ul>
        <li>Reconciles CV and LinkedIn profile information before it is used in applications.</li>
        <li>Ranks opportunities and target companies, then organises people and conversations around each role.</li>
        <li>Supports LinkedIn Easy Apply and <b>27 ATS platforms</b>.</li>
        <li>Pauses for logins, CAPTCHAs, unfamiliar questions, uncertain submissions, and final review.</li>
      </ul>
      <p><sub><b>Built with:</b> TypeScript · Manifest V3 · Vite · Zod · Vitest · IndexedDB</sub></p>
      <p><img src="./assets/referral-scout-tests.svg" alt="869 tests across 55 files" /></p>
      <p>
        <a href="https://referral-scout.vercel.app/"><img src="./assets/badges/project.svg" alt="Visit Referral Scout" /></a>
        <a href="https://microsoftedge.microsoft.com/addons/detail/referral-scout-jobs-and-/lhfibhgokebhefdagadklckepkbbljhc"><img src="./assets/badges/edge-addons.svg" alt="Get Referral Scout on Edge Add-ons" /></a>
        <a href="https://github.com/arpitsingh6055/Referral-Scout"><img src="./assets/badges/source.svg" alt="Referral Scout source code" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>🔒 SheCare</h3>
      <p><b>Android application · MVP · Not yet released</b></p>
      <p>An offline-first cycle tracker built around one principle: personal cycle records should stay on the user’s phone.</p>
      <p><sub><b>Architecture:</b> Flutter app → local cycle engine → encrypted SQLCipher vault → no network permission.</sub></p>
      <ul>
        <li>Stores cycle data in an encrypted SQLCipher database with Keystore-backed key storage.</li>
        <li>No account, cloud sync, ads, tracking, or internet permission.</li>
        <li>Labels calendar estimates, explains their basis, and withholds a date when cycle history is too irregular.</li>
        <li>Includes reminders, optional app lock, and encrypted backup/export.</li>
      </ul>
      <p><sub><b>Built with:</b> Flutter · Dart · SQLCipher · Android Keystore</sub></p>
      <p><img src="./assets/shecare-tests.svg" alt="86 unit and widget tests" /> <img src="./assets/shecare-status.svg" alt="MVP, not released" /></p>
      <p>
        <a href="https://arpitsingh6055.github.io/SheCare/"><img src="./assets/badges/project.svg" alt="Explore SheCare" /></a>
        <a href="https://github.com/arpitsingh6055/SheCare"><img src="./assets/badges/source.svg" alt="SheCare source code" /></a>
      </p>
      <sub>SheCare is not a released or clinically validated product. Its calendar estimates are not contraception. Clinician review, physical-device testing, an independent security review, and release preparation remain open.</sub>
    </td>
  </tr>
</table>

### 🕹️ [Pacman Master](https://packmanmaster.vercel.app/)

A browser-game experiment built with **JavaScript and HTML5 Canvas**, featuring keyboard movement, chasing ghosts, power dots, and collision detection.

## `05` · My current toolkit

<div align="center">
  <img src="./assets/technology-toolkit.svg" width="100%" alt="Technology toolkit grouped into languages and backend, cloud delivery and infrastructure, and application and data security." />
</div>

<sub>This is a record of tools used in my work and documented projects—not a ranking of proficiency.</sub>

## `06` · GitHub activity

<div align="center">
  <img src="./assets/github-native-activity.svg" width="100%" alt="GitHub-native activity: no third-party stats snapshot; GitHub's own contribution graph remains the source of truth." />
</div>

The contribution graph on my [GitHub profile](https://github.com/arpitsingh6055) is rendered by GitHub itself. I’ve intentionally left out third-party stats cards: cached contribution counts and language breakdowns can be stale, unavailable, or easy to misread.

## `07` · A few principles I work by

- **Start with the user’s problem.** Understand the workflow and the people affected before choosing the technology.
- **Design for the exception.** Logins, missing information, failed steps, and recovery paths are part of the product.
- **Keep people in control.** Uncertain or consequential actions need clear approval points.
- **Treat trust as a requirement.** Security, privacy, and maintainability belong in the design from the beginning.
- **Be precise about maturity.** Distinguish what is shipped, what is an MVP, and what has not yet been validated.

---

<div align="center">

### Have a useful problem to explore?

I’m interested in conversations around **product development, fintech workflows, applied AI, and engineering systems**.

<a href="https://www.linkedin.com/in/arpit45/"><img src="./assets/badges/linkedin.svg" alt="Connect on LinkedIn" /></a>
<a href="https://myportfolio-arpit-9005.vercel.app/"><img src="./assets/badges/portfolio.svg" alt="Explore my portfolio" /></a>

<img src="./assets/footer-wave.svg" width="100%" alt="Navy and cyan closing wave" />

<sub>Built with curiosity. Improved in public. Focused on useful things.</sub>

</div>
