import os
import requests
import json
from datetime import datetime

OPENAI_KEY = os.environ.get("OPENAI_KEY", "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")
RESEND_KEY = os.environ.get("RESEND_KEY", "re_VwEmwGgf_6DYbDFgqKXQmbN9jE1T8KtUw")
FROM_EMAIL = "Rian's Song Foundation <riansong@support.phyllishannahthompson.com>"
TO_EMAIL = "info@riansong.com"

FOUNDATION_SYSTEM = """You are working for Rian's Song Foundation, a 501(c)(3) nonprofit (EIN: 99-4499474) focused on fentanyl poisoning awareness, mental health support, and substance abuse prevention for teenage girls and young women in Atlanta, GA and Philadelphia, PA.

Programs: Narcan distribution, hygiene kits, parent education classes, free Wednesday night group counseling (Dr. Lisa Weinberg, licensed therapist), scholarship fund for rehab/detox, quarterly awareness events.

Founder: Phyllis Thompson | Email: info@riansong.com | Website: riansong.com | Phone: (678) 203-5389

Write all content warmly, specifically, and professionally. Never use em dashes. Format output as clean HTML."""

AGENTS = {
    "donor_research": {
        "name": "Corporate Donor Research + Outreach",
        "subject": "Rian's Song Foundation - Weekly Donor Research + Outreach Emails",
        "prompt": """Research and identify 8 companies or foundations that are strong donor or sponsor candidates for Rian's Song Foundation this week.

Focus on: pharmaceutical companies with naloxone products (Emergent BioSolutions, Pfizer, CVS Health, Walgreens), mental health organizations, women's empowerment foundations (Dove Self-Esteem Project, Tory Burch Foundation), Atlanta/Philadelphia community foundations, corporate CSR programs, faith-based organizations, government grants (SAMHSA, HRSA).

For each provide:
1. Organization name and type
2. Why they align with our mission
3. Their giving program and how to apply
4. Best contact method (website, grant portal, email)
5. A ready-to-send outreach email (150-200 words, warm, specific, from Phyllis Thompson at info@riansong.com)

Format as clean HTML with each donor in a separate section with a purple (#6B21A8) header bar. Include a suggested subject line for each outreach email."""
    },
    "school_outreach": {
        "name": "School + Organization Outreach",
        "subject": "Rian's Song Foundation - Weekly School + Organization Outreach",
        "prompt": """Generate a school and organization outreach package for Rian's Song Foundation this week.

Goals:
1. Recruit girls ages 13-21 for free Wednesday night group counseling (Dr. Lisa Weinberg, licensed therapist)
2. Secure speaking engagements for Phyllis Thompson on fentanyl awareness and substance abuse prevention
3. Build partnerships with schools, churches, community centers in Atlanta, GA and Philadelphia, PA

Generate:
A. 5 specific Atlanta-area schools or organizations to contact this week (name, address, phone, email, contact person if possible)
B. 5 ready-to-send outreach emails (one per org, 150-200 words each, from Phyllis Thompson)
C. A speaking engagement phone pitch (100 words) Phyllis can use when calling organizations
D. 3 social media captions to recruit girls for the Wednesday program

Format as clean HTML with clear sections."""
    },
    "seo_blog": {
        "name": "SEO Blog Posts",
        "subject": "Rian's Song Foundation - Weekly SEO Blog Post Drafts",
        "prompt": """Write 2 SEO-optimized blog posts for riansong.com this week.

Blog Post 1: Focus on fentanyl awareness for parents - signs to watch for, how to talk to teens, Narcan resources
Blog Post 2: Focus on mental health support for teenage girls - the Wednesday night counseling program, how to access it, what to expect

For each post provide:
1. SEO title (60 chars max)
2. Meta description (155 chars max)
3. Full blog post (800-1000 words)
4. 5 target keywords
5. Suggested internal links

Format as clean HTML with proper heading hierarchy (H1, H2, H3)."""
    },
    "event_planning": {
        "name": "Quarterly Event Planning Brief",
        "subject": "Rian's Song Foundation - Quarterly Event Planning Brief",
        "prompt": """Create a comprehensive quarterly event planning brief for Rian's Song Foundation.

Include:
1. 3 event concepts for the next quarter (awareness walks, fundraising galas, community workshops)
2. For each event: theme, target audience, venue suggestions (Atlanta/Philadelphia), budget estimate, sponsorship opportunities, marketing plan
3. A 90-day event calendar with key milestones
4. Vendor and partner recommendations
5. Grant opportunities specifically for event funding
6. Social media campaign ideas for each event

Format as clean HTML with a professional event planning layout."""
    },
    "social_posts": {
        "name": "Weekly Social Media Posts",
        "subject": "Rian's Song Foundation - Weekly Social Media Posts (Facebook + Instagram)",
        "prompt": """Create a full week of social media content for Rian's Song Foundation's Facebook and Instagram pages.

Create 7 days of posts (Monday-Sunday) for both platforms:
- Facebook: longer form (100-150 words), community-focused, shareable
- Instagram: shorter (50-75 words), visual description, hashtags

Content themes to rotate:
- Fentanyl awareness and prevention
- Wednesday night counseling program promotion
- Survivor stories and hope
- Narcan training and distribution
- Community events and partnerships
- Fundraising and donation asks
- Educational content for parents

Format as clean HTML with each day clearly labeled. Include copy that is ready to paste directly into Facebook and Instagram."""
    }
}


def call_openai(prompt):
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {OPENAI_KEY}", "Content-Type": "application/json"},
        json={
            "model": "gpt-4o",
            "messages": [
                {"role": "system", "content": FOUNDATION_SYSTEM},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 4000
        },
        timeout=120
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def send_email(subject, html_content):
    resp = requests.post(
        "https://api.resend.com/emails",
        headers={"Authorization": f"Bearer {RESEND_KEY}", "Content-Type": "application/json"},
        json={
            "from": FROM_EMAIL,
            "to": [TO_EMAIL],
            "subject": subject,
            "html": html_content
        },
        timeout=30
    )
    resp.raise_for_status()
    return resp.json().get("id")


def wrap_html(agent_name, content):
    date_str = datetime.now().strftime("%B %d, %Y")
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
body {{ font-family: Georgia, serif; max-width: 760px; margin: 0 auto; background: #faf7f2; padding: 32px; }}
.header {{ background: linear-gradient(135deg, #3b0764 0%, #6B21A8 100%); padding: 28px 32px; border-radius: 10px; margin-bottom: 28px; }}
.header h1 {{ color: white; margin: 0; font-size: 22px; }}
.header p {{ color: rgba(255,255,255,0.8); margin: 8px 0 0; font-size: 13px; }}
.content {{ background: white; border-radius: 10px; padding: 28px; border: 1px solid #e8d8cc; }}
.footer {{ color: #b8a090; font-size: 11px; text-align: center; margin-top: 24px; }}
</style>
</head>
<body>
<div class="header">
  <h1>Rian's Song Foundation</h1>
  <p>{agent_name} &nbsp;|&nbsp; {date_str}</p>
</div>
<div class="content">
{content}
</div>
<div class="footer">
  Rian's Song Foundation &nbsp;|&nbsp; info@riansong.com &nbsp;|&nbsp; riansong.com &nbsp;|&nbsp; (678) 203-5389
</div>
</body>
</html>"""


def run_agent(agent_key):
    agent = AGENTS[agent_key]
    print(f"[{agent['name']}] Generating content...")
    content = call_openai(agent["prompt"])
    html = wrap_html(agent["name"], content)
    email_id = send_email(agent["subject"], html)
    print(f"[{agent['name']}] Email sent! ID: {email_id}")
    return email_id


def run_all():
    print(f"Running all 5 Rian's Song Foundation agents at {datetime.now()}\n")
    results = {}
    for key in AGENTS:
        try:
            results[key] = run_agent(key)
        except Exception as e:
            print(f"[{AGENTS[key]['name']}] ERROR: {e}")
            results[key] = None
    print(f"\nDone. Results: {results}")
    return results


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        agent_key = sys.argv[1]
        if agent_key == "all":
            run_all()
        elif agent_key in AGENTS:
            run_agent(agent_key)
        else:
            print(f"Unknown agent: {agent_key}. Options: {list(AGENTS.keys())} or 'all'")
    else:
        run_all()
