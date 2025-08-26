# WealthGPT Enterprise (SEBI Intermediary Edition)

Production-ready skeleton for an **advisor platform** with SEBI-aware controls:
- Role-based access control (RBAC) & OAuth2/SSO hooks
- Audit trail & advice lifecycle (draft → review → approve → publish)
- Suitability/risk profiling before recommendations
- Product universe with approvals (MF/PMS/AIF/ETF as categories; product names optional/controlled)
- No order execution; route to broker OMS if enabled by your policy
- Document vault (CAS, KYC, consents) with PII encryption
- India timezone by default (Asia/Kolkata)

> ⚠️ **Compliance**: Educational scaffold. You must validate with your Compliance Officer and legal counsel.
