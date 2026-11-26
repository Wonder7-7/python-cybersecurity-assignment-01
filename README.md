# CyberGuard Security System

CyberGuard is a beginner-level, Python-based security monitoring tool. It collects basic account information, checks login activity, assesses password strength and prints a security report for the analyst. The report changes depending on the information entered.

> Built as part of the CyberRookies programme (Educ8Africa).

## Features

1. **Welcome screen**: a professional start-up banner.
2. **User information collection**: username, email, password, age, IP address, failed login attempts and account status (Active/Inactive converted to a Boolean).
3. **Security threat detection**:
   - 0 failed attempts: no failed login attempts detected
   - 1 to 4 failed attempts: low security alert
   - 5 or more failed attempts: critical warning, possible brute-force attack
   - Inactive account: account access is currently disabled
   - Active account with fewer than 5 attempts: no critical login threat detected
4. **Password strength checker** (length only):
   - Fewer than 8 characters: Weak
   - 8 to 11 characters: Moderate
   - 12 or more characters: Strong
5. **Security analyst report**: user information, security analysis, threat detection, final threat level (LOW / MEDIUM / HIGH / ACCOUNT INACTIVE) and a recommendation. **The password is never displayed.**

Extras:a brute-force risk score (failed attempts ÷ 5 × 100).

## Python concepts used

Variables and naming, strings, integers, floats, Booleans, `input()`, `print()`, `type()`, type conversion (`int()`, `str()`), assignment and comparison operators, and `if` / `elif` / `else`. The program deliberately uses no loops, lists, dictionaries, functions, classes or exception handling.

## How to run

Requires Python 3.

```bash
git clone https://github.com/YOUR-USERNAME/cyberguard-security-system.git
cd cyberguard-security-system
python3 cyberguard.py
```

## Sample test scenarios

| Test | Failed attempts | Status | Password length | Expected result |
|---|---|---|---|---|
| Normal account | 0 | Active | 13 (strong) | Threat level LOW |
| Suspicious account | 7 | Active | 13 (strong) | Threat level HIGH, brute-force warning |
| Disabled account | 2 | Inactive | 8 (moderate) | Account inactive warning |


## Security note

Use only sample passwords when testing. This is an educational tool: password length alone is not a complete measure of password security.

## Author

Steve Donkor Hark
