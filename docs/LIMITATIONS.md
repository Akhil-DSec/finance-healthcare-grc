# Limitations

Be honest about what this project is not.

1. **Not compliant, certified, or audited.** Nothing in this project is a
   HIPAA compliance determination, a PCI DSS assessment, a GLBA/FFIEC
   examination result, or a SOC 2 report. The PCI DSS content is an
   internal *readiness* review — no QSA, no ROC, no AOC. The audits are
   internal, synthetic gap assessments.
2. **All data is synthetic.** "Meridian Health & Capital", every vendor,
   every person, and every figure is invented. No real PHI, cardholder
   data, NPI, or PII exists in this project.
3. **No authentication.** The Streamlit app has no login. Authentication
   and role-based access live in the companion SecureGRC project. Do not
   deploy this app as-is for real use.
4. **No live integrations.** No Splunk, no EHR, no core banking system, no
   payment processor is connected. There are no real log feeds.
5. **Framework mappings are summaries.** Control text paraphrases the
   public standards for lab mapping. For real work, read the actual
   regulation (45 CFR Part 164, PCI DSS v4.0, 16 CFR Part 314, FFIEC
   handbook) and get qualified advice.
6. **No Streamlit dashboard screenshot.** The build VM is headless, so no
   screenshot of the running dashboard was taken or fabricated. The user
   must take one on their own machine after running the app.
7. **SQLite only.** Single-file database, no concurrency handling, no
   backups. Fine for a lab; not for production.
8. **PDF reports are simple.** reportlab generates clean text PDFs, but
   they have no charts embedded and no digital signature.
