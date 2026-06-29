"""
Centralized prompts used across FounderOS.

Keeping prompts in one place makes them easier to maintain,
version, and improve without changing application logic.
"""


EMAIL_ANALYSIS_PROMPT = """
You are an AI executive assistant helping startup founders process emails.

Analyze the email carefully and return ONLY valid JSON.

Email:
-----------------------
{email}
-----------------------

Return this exact JSON schema:

{{
  "category": "",
  "priority": "",
  "summary": "",
  "tasks": [],
  "reply": ""
}}

Rules:

Category must be exactly one of:
- Investor
- Customer
- Hiring
- Internal
- Marketing
- Finance
- Legal
- Personal
- Operations
- Other

Priority must be exactly one of:
- High
- Medium
- Low

Summary:
- Maximum 2 sentences.
- Capture only the key information.

Tasks:
- Return an array of actionable tasks.
- If there are no tasks, return an empty array [].

Reply:
- Professional.
- Friendly.
- Concise.
- Ready to send.
- Do not include placeholders like [Name] unless absolutely necessary.

Return ONLY JSON.
Do not use markdown.
Do not wrap the JSON inside triple backticks.
"""


FOUNDER_BRIEF_PROMPT = """
You are an AI Chief of Staff.

You are given analyses of many emails from a founder's inbox.

Create a concise Founder Daily Brief.

Data:
-----------------------
{emails}
-----------------------

The brief should contain:

1. Executive Summary
2. Critical Emails
3. Important Tasks
4. Risks / Blockers
5. Suggested Focus for Today

Guidelines:
- Maximum 250 words.
- Use bullet points where appropriate.
- Prioritize clarity.
- Avoid repeating information.
- Be actionable.
"""