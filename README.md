<div align="center">

# ARPIT SINGH

**Product-minded engineer · Backend, cloud & workflow automation**

I build software that makes complex workflows easier to run—from enterprise release automation to independent user-facing products.

[Portfolio](https://myportfolio-arpit-9005.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arpit45/) · [GitHub](https://github.com/arpitsingh6055) · [LeetCode](https://leetcode.com/arpit/)

</div>

---

## `01` · The short version

I bring together **backend and cloud engineering, workflow automation, and hands-on product development**. At Oracle Financial Services Software, I built deployment tooling, improved release visibility, automated delivery workflows, and worked on operational security for enterprise banking products.

I also build independent products: **Referral Scout**, a Chrome and Edge extension for job discovery, referral outreach, and application workflows; and **SheCare**, an offline-first Android cycle-tracking app built around on-device privacy.

I’m pursuing a **PGDM (Core) at IMT Ghaziabad (2026–2028)**, with an interest in connecting technical execution to product decisions and business outcomes.

> **Current focus:** turn recurring user and operational problems into workflows that are useful, reliable, and safe to automate.

<div align="center">
<table>
  <tr>
    <td align="center" width="33%"><b>PRODUCT & WORKFLOWS</b><br/><sub>Problem framing · Workflow design · User control</sub></td>
    <td align="center" width="33%"><b>ENGINEERING</b><br/><sub>Backend · APIs · Cloud · Automation</sub></td>
    <td align="center" width="33%"><b>RELIABILITY</b><br/><sub>Security · Recovery · Observability · Privacy</sub></td>
  </tr>
</table>
</div>

## `02` · The perspective I bring

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧠 Product & workflow design</h3>
      <ul>
        <li>Translate recurring user and operational problems into usable workflows</li>
        <li>Gather requirements and map hand-offs, approvals, and status visibility</li>
        <li>Design for exceptions and user decisions—not only the happy path</li>
        <li>Balance usefulness with technical and operational constraints</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🤖 AI-supported workflows</h3>
      <ul>
        <li>AI-assisted upgrade-readiness and job-search workflows</li>
        <li>Use model assistance where it improves a specific task</li>
        <li>Keep human review around uncertain or consequential actions</li>
        <li>Consider task success, failure handling, and user control—not just generated output</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>⚙️ Backend & cloud engineering</h3>
      <ul>
        <li>Node.js services, REST APIs, and asynchronous workflows</li>
        <li>SQL, data handling, authentication, and rate limiting</li>
        <li>Cloud infrastructure, containers, and CI/CD</li>
        <li>Deployment automation and operational tooling</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔐 Security & operational quality</h3>
      <ul>
        <li>Patch automation, CVE remediation, and security hardening</li>
        <li>Rollback, health monitoring, and release visibility</li>
        <li>Encrypted on-device storage and privacy-conscious design</li>
        <li>Clear failure states and recoverable workflows</li>
      </ul>
    </td>
  </tr>
</table>

## `03` · Engineering, in the real world

<details open>
<summary><b>Oracle Financial Services Software · Technical Associate Consultant</b> <sub>— Core & digital banking · August 2023–June 2026</sub></summary>
<br/>

- Built **Digx Deploy**, a self-service OCI deployment platform for **50+ engineers**, with rollback and live health monitoring.
- Developed an **Oracle APEX release-status hub** that consolidated build, deployment, and job tracking for **50+ teams**.
- Automated core-banking release workflows through GitLab CI, Docker, and Kubernetes, with quality checks built into the delivery process.
- Developed an AI-assisted upgrade-readiness tool to reduce manual patchset checks and trial-and-error during banking-software upgrades.
- Contributed to **100% OS and WebLogic patch compliance** across managed servers through patch automation, critical-CVE remediation, and security hardening.

</details>

<details>
<summary><b>AI-Bharata (AMPIY) · Backend Intern</b> <sub>— Backend & AWS · February–August 2022</sub></summary>
<br/>

- Built authenticated, rate-limited Node.js/Express APIs for a cryptocurrency trading platform and optimised SQL queries for concurrent workloads.
- Developed a serverless KYC document workflow using AWS Lambda and Amazon S3.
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

### 🔎 [Referral Scout](https://referral-scout.vercel.app/)

**Chrome & Edge extension · [Source code](https://github.com/arpitsingh6055/Referral-Scout) · [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/referral-scout-jobs-and-/lhfibhgokebhefdagadklckepkbbljhc)**

A local-first job-search assistant that brings **CV-aware job discovery, company prioritisation, potential-referrer research, outreach drafting, and application assistance** into one browser workflow.

- Matches LinkedIn roles against a candidate’s CV and profile, then ranks opportunities by fit.
- Finds potential referrers and prepares personalised outreach for the user to review.
- Supports LinkedIn Easy Apply and **27 ATS platforms**; pauses for logins, CAPTCHAs, unfamiliar questions, and final review.
- Uses human-in-the-loop controls so uncertain or consequential actions return to the user instead of proceeding silently.

*Built with: TypeScript · Chrome/Edge Manifest V3 · Vite · IndexedDB · Vitest*

### 🔒 [SheCare](https://arpitsingh6055.github.io/SheCare/)

**Android preview · v0.1.0 · [Source code](https://github.com/arpitsingh6055/SheCare) · [Release notes](https://github.com/arpitsingh6055/SheCare/releases)**

An offline-first cycle-tracking app designed around a simple rule: **cycle records stay on the user’s phone**.

- Stores records in an encrypted SQLCipher database; no account, cloud sync, ads, trackers, or internet permission.
- Shows estimates as ranges with an explanation of the data behind them, and withholds an estimate when cycle history is too irregular.
- Includes cycle logging, calendar, insights, reminders, optional app lock, and encrypted backup/export.

*Built with: Flutter · Dart · SQLCipher · Android Keystore*

<sub>SheCare is an early Android preview, not clinically validated, and not a contraceptive method. It is not on Google Play yet.</sub>

### 🕹️ [Pacman Master](https://packmanmaster.vercel.app/)

A small browser-game experiment built with JavaScript and HTML5 Canvas, featuring keyboard movement, chasing ghosts, power dots, and collision detection.

## `05` · My current toolkit

**Languages & backend**  
`TypeScript` · `JavaScript` · `Python` · `Node.js` · `Express` · `SQL` · `PostgreSQL` · `Redis`

**Cloud, delivery & infrastructure**  
`OCI` · `AWS (Lambda, S3, EKS)` · `Docker` · `Kubernetes` · `Terraform` · `Jenkins` · `GitLab CI` · `GitHub Actions` · `Linux` · `Bash`

**Application & data**  
`Flutter` · `Dart` · `SQLCipher` · `Android Keystore` · `Oracle APEX` · `Vite` · `Vitest` · `IndexedDB`

<sub>This list reflects tools used in my work and documented projects; it is not a ranking of proficiency.</sub>

## `06` · GitHub activity

For current contributions, pinned repositories, and recent updates, see **[my GitHub profile](https://github.com/arpitsingh6055)**. I’ve kept this section free of third-party statistics cards so the README’s content does not depend on external SVG services or their availability.

A few repositories to start with:

- [Referral Scout](https://github.com/arpitsingh6055/Referral-Scout) — Chrome & Edge workflow assistant
- [SheCare](https://github.com/arpitsingh6055/SheCare) — offline-first Android application

## `07` · How I work

- **Start with the problem.** Understand the workflow and the people affected before choosing the technology.
- **Design for the exception.** Logins, failed steps, missing information, and recovery paths are part of the product.
- **Keep people in control.** Uncertain or consequential actions should have clear approval points.
- **Treat trust as a requirement.** Security, privacy, and maintainability belong in the design from the beginning.
- **Be precise about maturity.** Distinguish what is shipped, what is a preview, and what has not yet been validated.

---

<div align="center">

### Have a workflow worth improving?

I’m interested in **product engineering, fintech systems, workflow automation, and practical AI-enabled products**.

[Portfolio](https://myportfolio-arpit-9005.vercel.app/) · [Connect on LinkedIn](https://www.linkedin.com/in/arpit45/) · [LeetCode](https://leetcode.com/arpit/)

</div>
