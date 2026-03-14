# TalentFlow: Bias Mitigation Plan

## 1. Identified Bias Points
Based on the Responsible AI Canvas, the following bias points have been identified across the AI lifecycle:
1. **Data Collection Edge**: Historic hiring data heavily skews toward candidates from elite universities and specific geographic zip codes. *(Risk: Fairness)*
2. **Model Training Edge**: The algorithm might utilize proxies for protected classes (e.g., zip code acting as a proxy for race/socioeconomic status; graduation year acting as a proxy for age). *(Risk: Fairness, Privacy)*
3. **Decision/Post-Decision Edge**: Candidates are automatically rejected without an explanation or appeal process, meaning algorithmic errors are never caught or corrected. *(Risk: Transparency, Accountability)*

---

## 2. Interventions & Mitigation Strategies

### A. Data-Level Interventions
* **Strategy**: Feature Disentanglement & Proxy Exclusion
* **Risk Addressed**: Model Training Bias (Fairness)
* **Description**: Before model training, we will conduct a correlation analysis to identify and scrub features that act as proxies for protected demographic traits (such as zip codes or high-school names). We will also intentionally rebalance the training data to ensure adequate representation of historically underrepresented demographics.
* **Success Metric**: A statistically insignificant correlation between the final training features and shielded demographic classes, verified via a pre-training equity audit.

### B. Model-Level Interventions
* **Strategy**: Subgroup Performance Constraints & Feature Attribution
* **Risk Addressed**: Accuracy Disparity & Historical Bias Amplification
* **Description**: Implement mathematical fairness constraints during model optimization ensuring the false-negative rate (incorrectly rejecting a qualified candidate) is equalized across all demographic subgroups. Additionally, integrate SHAP-based feature attribution so the model outputs exactly *which* resume skills drove the ranking.
* **Success Metric**: The false-negative rate variance between the highest and lowest-performing demographic subgroups must remain below 5%. Explainability modules must trigger successfully on 100% of shortlisted profiles.

### C. Process-Level Interventions
* **Strategy**: Human-in-the-Loop (HITL) Review for Borderline Cases & Candidate Appeals
* **Risk Addressed**: Opaque Automated Rejections (Accountability, Transparency)
* **Description**: The model will not be allowed to automatically reject candidates falling within the 40th–60th percentile "borderline" confidence band; these must route to a human recruiter. Furthermore, an automated link will be added to all rejection emails allowing candidates to request a manual human review if they believe the AI parsing failed.
* **Success Metric**: An audit logs 100% of borderline cases receiving human sign-off. The appeals process maintains an SLA of 5 days for a manual human response.
