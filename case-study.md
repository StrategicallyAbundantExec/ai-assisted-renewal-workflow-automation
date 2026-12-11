# Renewal operations case study (simulation)

## Objective
Reduce repetitive review work and make renewal deadlines visible at scale.

## Workflow
Export approved CRM data → validate IDs and dates → classify by days to expiry → append migration and contract-review flags → produce queue and revenue summary → assign owners and review exceptions.

## Operating cadence
Expired and 0–30 days: daily review; 31–60 days: weekly; 61–90 days: weekly planning; 90+ days: monthly monitoring. Exceptions require data stewardship.

## Measurement plan
Measure manual baseline minutes per record and automated run plus human review time on the same sample. Savings = baseline time minus new process time. Track missed deadlines, exception resolution, queue coverage and false classifications. No realized time savings or retention uplift is claimed.

## Limitations
This prototype assumes a single currency, one expiry per circuit and valid numeric MRR. It does not integrate with Salesforce or Gainsight, determine legal liability, send notifications or predict churn. Production rollout needs schema validation, access controls, owner mapping, audit logging and approved integrations.
