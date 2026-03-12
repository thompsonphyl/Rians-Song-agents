# Rian's Song Foundation - Automated Agents

Five AI-powered agents that generate and email weekly content to info@riansong.com.

## Agents

| Agent | Schedule | Description |
|-------|----------|-------------|
| `donor_research` | Every Monday 9am | 8 corporate donor/sponsor candidates with outreach emails |
| `school_outreach` | Every Tuesday 9am | 5 schools/orgs to contact, outreach emails, speaking pitch |
| `seo_blog` | Every Wednesday 9am | 2 SEO-optimized blog post drafts for riansong.com |
| `event_planning` | Every Thursday 9am | Quarterly event planning brief with 3 event concepts |
| `social_posts` | Every Friday 9am | Full week of Facebook + Instagram posts |

## Run Manually

```bash
# Run all agents
python agents.py

# Run a specific agent
python agents.py donor_research
python agents.py school_outreach
python agents.py seo_blog
python agents.py event_planning
python agents.py social_posts
```

## Environment Variables

Set these in Railway (or in a `.env` file locally):

```
OPENAI_KEY=sk-...
RESEND_KEY=re_...
```

## Deploy to Railway

1. Push this folder to a GitHub repository
2. Go to railway.app and create a new project from that repo
3. Add environment variables: OPENAI_KEY and RESEND_KEY
4. Railway will automatically create 5 cron job services from railway.toml
5. Each agent runs on its weekly schedule and emails results to info@riansong.com
