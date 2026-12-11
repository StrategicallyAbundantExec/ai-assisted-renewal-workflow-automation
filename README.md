# AI-Assisted Renewal Workflow Automation

A simulated telecom Customer Success operations project demonstrating repeatable renewal triage across 2,000 fictional circuits and 20 accounts. The working automation uses deterministic Python rules; AI is optional for drafting summaries, not for making contract decisions.

## Business problem
Manual expiry reviews can obscure upcoming renewals, migration dependencies and contractual exceptions. A consistent queue helps teams prioritize and assign work.

## Sample results (as of December 10, 2026)
| Queue | Circuits | Annualized revenue |
|---|---:|---:|
| 0–30 days | 132 | $726,804.00 |
| 31–60 days | 117 | $669,828.00 |
| 61–90 days | 128 | $681,048.00 |
| 90+ days | 1210 | $6,753,936.00 |
| Closed | 154 | $881,640.00 |
| Exception | 11 | $56,712.00 |
| Expired | 248 | $1,287,948.00 |

Annualized revenue is exposure, not predicted churn or retained revenue. All data is synthetic.

## Run locally on Mac
Open Terminal, type `cd ` and drag the extracted folder into Terminal, then press Return. Run `python3 renewal_workflow.py` (Python 3 required). Run `python3 test_workflow.py` to check date boundaries. No third-party packages or API keys needed. Open output/renewal_queue.csv in Excel and filter by queue or account.

## Files
- synthetic_circuits.csv: input dataset
- renewal_workflow.py: working triage automation
- output/: generated queue and summary
- test_workflow.py: boundary tests
- case-study.md: business rationale and controls
- ai-playbook.md: optional AI drafting workflow

## Controls
No automated emails, CRM changes, contract interpretations or renewals. Human approval required. Missing dates route to exceptions; duplicate IDs stop processing. Closed records are excluded from active queues.
