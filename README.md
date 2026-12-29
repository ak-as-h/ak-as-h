<!-- Akash H / Code Playground: original animated artwork, native GitHub navigation and collapsible project cases. -->
<div align="center">
  <a href="#choose-a-route"><img src="assets/playground-cover.svg" width="100%" alt="Akash H, Full Stack Developer. Code Playground: build, solve, ship. Open project routes." /></a>
  <br/>
  <a href="https://portfolio-akashh.vercel.app/"><b>Portfolio ↗</b></a> &nbsp; / &nbsp;
  <a href="https://linkedin.com/in/akash-h-/"><b>LinkedIn ↗</b></a> &nbsp; / &nbsp;
  <a href="https://github.com/ak-as-h?tab=repositories"><b>Repositories ↗</b></a>
</div>

## Choose a route

<i>Pick a tile to jump into that part of my work.</i>

<table>
<tr>
<td width="33%"><a href="#route-01--systems"><img src="assets/route-systems.svg" width="100%" alt="Route 01: Systems — business and operations, VYRON CRM, Oakridge and Smart Grocery OS" /></a></td>
<td width="33%"><a href="#route-02--intelligence"><img src="assets/route-intelligence.svg" width="100%" alt="Route 02: Intelligence — Solitude AI" /></a></td>
<td width="33%"><a href="#route-03--everyday"><img src="assets/route-everyday.svg" width="100%" alt="Route 03: Everyday — FreshKeep and Resume Builder" /></a></td>
</tr>
</table>

| [Meet the developer](#about-akash) | [Toolkit](#toolkit) | [Try the debugging challenge](#bonus-round) |
| :---: | :---: | :---: |

## About Akash

I'm **Akash H**, a Full Stack Developer based in Thiruvananthapuram, Kerala, working with Python and modern web technologies. I'm a Computer Science and Engineering graduate interested in **AI engineering**, LLM integration, agentic systems and intelligent business automation.

**What I build:** responsive interfaces, REST APIs, authentication and database-backed applications.

## Route 01 / Systems

> **Problem space:** Making complex business and operational workflows easier to manage.

### VYRON CRM

**Customer relationship management.** A multi-user CRM prototype for sales, customer enquiries and team workflows.

<details>
<summary><b>Inspect the workflow</b> — Lead → Pipeline → Quotation</summary>

```text
Customer enquiry
    └── Lead record
         └── Sales pipeline
              └── Itemized quotation
                   └── Reporting and follow-up
```

The project connects lead management, deals, quotations, tasks and reports with role-based access. The diagram is a conceptual walkthrough; some live screens may require sign-in.

</details>

<sub>Next.js · TypeScript · Tailwind CSS · MongoDB</sub>

[**Launch demo ↗**](https://industrial-intelligence-os.vercel.app) · [Source code ↗](https://github.com/ak-as-h/Industrial-Intelligence-OS)

### Oakridge School Management

**Education systems.** Prototype for staff, student and parent portals, attendance, examinations and academic workflows.

<details>
<summary><b>Inspect the workflow</b> — Role → Portal → Academic records</summary>

Role-specific portals organize school operations: staff can manage school workflows, while students and parents access relevant information.

</details>

<sub>Next.js · TypeScript · Supabase</sub>

[**Launch demo ↗**](https://oakridge-school-management-system.vercel.app) · [Source code ↗](https://github.com/ak-as-h/School-Management-System-Prototype)

### Smart Grocery OS

**Retail operations.** Prototype connecting sales, inventory management, employee roles, approvals and analytics.

<details>
<summary><b>Inspect the workflow</b> — Inventory → POS → Reports</summary>

Point of sale, stock management and operational dashboards bring retail activities into one interface.

</details>

<sub>React · Node.js · Express · Supabase · PostgreSQL</sub>

[**Launch demo ↗**](https://smart-grocery-os-rho.vercel.app) · [Source code ↗](https://github.com/ak-as-h/Smart-Grocery-System-Prototype)

[↑ Choose another route](#choose-a-route)

## Route 02 / Intelligence

> **Problem space:** Exploring how AI can support useful, human-centered experiences.

### Solitude

**AI-assisted mental wellness.** An application with conversational support, mood tracking, breathing exercises and voice interaction.

<details>
<summary><b>Inspect the workflow</b> — Conversation → Wellness tools</summary>

The app brings a conversational AI experience together with self-guided wellness features. It is designed as a supportive tool, not a replacement for professional care.

</details>

<sub>React / Next.js · Supabase · Ollama</sub>

[**Launch public preview ↗**](https://solitudeai.vercel.app)

[↑ Choose another route](#choose-a-route)

## Route 03 / Everyday

> **Problem space:** Turning everyday tasks into straightforward digital workflows.

### FreshKeep

**Food inventory.** Track expiry dates, search and filter items, view inventory statistics and manage CRUD operations.

<details>
<summary><b>Inspect the workflow</b> — Add item → Track expiry → Review inventory</summary>

The frontend integrates with a REST API and helps users monitor food items and expiry countdowns.

</details>

<sub>React · Tailwind CSS · Axios · JSON Server</sub>

[**Launch demo ↗**](https://fresh-keep-fe.vercel.app) · [Source code ↗](https://github.com/ak-as-h/Fresh-Keep-FE)

### Resume Builder

**Productivity.** Form-based résumé editing, live previews and downloadable PDF résumés.

<details>
<summary><b>Inspect the workflow</b> — Enter information → Preview → Export PDF</summary>

Users fill in résumé sections, review the evolving preview and download a PDF version.

</details>

<sub>React · Material UI · Axios · jsPDF</sub>

[**Launch demo ↗**](https://resume-builder-fe-akash.vercel.app) · [Source code ↗](https://github.com/ak-as-h/ResumeBuilder-FE)

[↑ Choose another route](#choose-a-route)

<sub>Some applications require sign-in. Source links are included for public repositories.</sub>

## Bonus round

<img src="assets/puzzle-header.svg" alt="Bonus round: Escape the bug" width="100%" />

**Can you spot the Python bug?** Pick the output you expect. Click your choice to reveal the result.

```python
def add_task(task, tasks=[]):
    tasks.append(task)
    return tasks

print(add_task("Build"))
print(add_task("Deploy"))
```

<details>
<summary><b>A.</b> ['Build'] then ['Deploy']</summary>

Not quite. The default list is created once, when the function is defined. Both calls reuse it.

</details>

<details>
<summary><b>B.</b> ['Build'] then ['Build', 'Deploy']</summary>

**Correct!** The list is mutable, and it persists between calls that omit the second argument.

```python
def add_task(task, tasks=None):
    if tasks is None:
        tasks = []
    tasks.append(task)
    return tasks
```

Now each call gets a new list by default.

</details>

<details>
<summary><b>C.</b> TypeError on the second call</summary>

No error is raised. Python permits mutable default arguments, but the result is easy to misinterpret.

</details>

## Toolkit

| Layer | Technologies |
| :--- | :--- |
| Languages | Python · JavaScript · TypeScript · SQL · HTML5 · CSS3 |
| Frontend | React.js · Next.js · Tailwind CSS · Material UI |
| Backend | Node.js · Express · REST APIs |
| Data | Supabase · PostgreSQL · MongoDB · Firebase |
| AI & ML | Ollama · LLM integration · TensorFlow · OpenCV |
| Tools | Git · GitHub · Vercel · Linux CLI |

**Education:** B.Tech in Computer Science & Engineering (2022–2026), John Cox Memorial CSI Institute of Technology, Trivandrum.

<div align="center">
<b>End of the index. Back to building.</b><br/>
<a href="https://portfolio-akashh.vercel.app/">Portfolio ↗</a> &nbsp;·&nbsp; <a href="https://linkedin.com/in/akash-h-/">Connect on LinkedIn ↗</a>
</div>
