# 🚀 FounderOS

**AI Founder Inbox Automation**

FounderOS is a lightweight AI-powered executive assistant that helps startup founders automate repetitive inbox operations. It analyzes incoming emails, prioritizes them, extracts actionable tasks, drafts professional replies, recommends the next action, and generates a Founder Daily Brief.

---

## Problem Statement

Startup founders spend a significant amount of time managing emails, prioritizing conversations, scheduling meetings, replying to customers, and identifying critical business opportunities.

FounderOS automates these repetitive workflows, allowing founders to focus on high-impact decisions instead of manual inbox management.

---

## Features

- 📂 Upload inbox as a CSV file
- 🤖 AI-powered email analysis using Google Gemini
- 🏷 Automatic email categorization
- 🔥 Priority assignment (High / Medium / Low)
- 📝 AI-generated summaries
- ✅ Action item extraction
- ✉ Draft professional email replies
- ⚡ Rule-based next action recommendation
- 🧠 Founder Daily Brief generation
- 📥 Download analysis as CSV

---

## Workflow

```
Upload CSV
      │
      ▼
Analyze Emails (Gemini)
      │
      ▼
Category + Priority + Summary
      │
      ▼
Extract Tasks + Draft Reply
      │
      ▼
Recommend Next Action
      │
      ▼
Founder Daily Brief
      │
      ▼
Download Report
```

---

## Project Structure

```
FounderOS/

├── app.py
│
├── agents/
│   ├── email_agent.py
│   ├── action_agent.py
│   └── founder_agent.py
│
├── utils/
│   ├── helpers.py
│   └── prompts.py
│
├── data/
│   └── sample_emails.csv
│
├── .env
├── requirements.txt
└── README.md
```

---

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- Pandas
- Python Dotenv

---

## Installation

Clone the repository.

```bash
git clone <repository-url>
```

Navigate to the project.

```bash
cd FounderOS
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application.

```bash
python -m streamlit run app.py
```

---

## Input Format

FounderOS expects a CSV file with the following columns:

| Sender       | Email                |
| ------------ | -------------------- |
| Rahul Sharma | Product demo request |
| Amit Verma   | Investor meeting     |
| Ananya Gupta | Login issue          |

---

## Sample Output

For every email FounderOS generates:

- Category
- Priority
- Summary
- Tasks
- Draft Reply
- Suggested Next Action

After processing all emails, the application generates a Founder Daily Brief summarizing the day's inbox.

---

## Future Improvements

- Gmail API integration
- Google Calendar integration
- Slack notifications
- Founder analytics dashboard
- CRM integration
- Multi-user authentication
- Task management integration
- AI-powered follow-up reminders

---

## Why FounderOS?

FounderOS demonstrates how AI agents can automate repetitive founder workflows by combining Large Language Models with deterministic business rules.

Instead of replacing human decision-making, FounderOS helps founders prioritize, organize, and respond to their inbox more efficiently.

---

## Author

**Heena Jhalani**

B.Tech Computer Science (Artificial Intelligence)

Built as part of the SaarthiOS AI Product Engineer Assignment.
