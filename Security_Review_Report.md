# Secure Coding Review Report


## 1. Hardcoded Credentials

Severity:
High

Issue:
Sensitive information stored directly in code.

Impact:
Attackers gaining access to credentials.

Recommendation:
Use environment variables or secret management.


## 2. SQL Injection

Severity:
Critical

Issue:
User input directly used in SQL query.

Impact:
Database compromise.

Recommendation:
Use prepared statements.


## 3. Input Validation

Severity:
Medium

Issue:
No checking of user input.

Impact:
Invalid or malicious data processing.

Recommendation:
Validate all user inputs.