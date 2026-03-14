# Responsible AI Canvas: TalentFlow Candidate Screening Model

## 1. Key Stakeholders
- **Direct Users**: TalentFlow Recruiters, Hiring Managers
- **Affected Parties**: Job Candidates (especially from underrepresented backgrounds or non-target schools)
- **Internal Oversight**: HR Leadership, Legal & Compliance Teams, AI Engineering Team
- **External Observers**: Regulators (e.g., EEOC), Tech and algorithmic fairness advocates

## 2. Main Data Sources
- **Historical Data**: Applicant Tracking System (ATS) data, historical hiring decisions (offers and rejections spanning 5+ years).
- **Active Data**: Uploaded candidate resumes, parsing outputs (skills, education, tenure).
- **Optional Data**: Standardized assessment scores (if integrated).

## 3. Model Decisions
- **Outputs**: Automated candidate ranking (1-100 score).
- **Actions**: Automated shortlisting of top-tier candidates; automated rejection emails for bottom-tier candidates.
- **Explainability**: Recruiter-facing dashboards highlighting the top 3 heavily weighted features for a given score.

## 4. Potential Harms (Ethical Risks)
- **Historical Bias Amplification**: The model may learn to penalize candidates from historically overlooked schools or genders if past recruiters favored specific demographics.
- **Opaque Automated Rejections**: Candidates receive instant rejections without understanding why or having an avenue to appeal, damaging TalentFlow’s brand trust.
- **Feedback Loops**: Shortlisted candidates get hired and generate new "successful" training data, while rejected profiles are ignored, permanently cementing the model's narrow definition of success.

## 5. Mitigations (High-Level)
- **Bias Auditing**: Pre-training checks on the historical dataset to identify and rebalance demographic skew.
- **Explanation UI**: Mandatory feature-attribution displays for recruiters to understand *why* a candidate was ranked highly, ensuring human-in-the-loop oversight.
- **Appeals Pathway**: A dedicated process for candidates to trigger a manual review of their automated rejection.
