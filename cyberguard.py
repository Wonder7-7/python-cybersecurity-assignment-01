# CyberGuard v1.0 - Personal Security Monitoring System
# Uses only: variables, str/int/float/bool, input(), print(), type(),
# type conversion, assignment/comparison operators, if/else.

line_double = "=" * 40
line_single = "-" * 40

# ---------------------------------------------------------------
# FEATURE 1: WELCOME SCREEN
# ---------------------------------------------------------------
print(line_double)
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print(line_double)
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

# ---------------------------------------------------------------
# FEATURE 2: USER INFORMATION COLLECTION
# ---------------------------------------------------------------
username = input("Enter username: ")
email = input("Enter email address: ")
password = input("Enter password: ")
age = int(input("Enter age: "))
ip_address = input("Enter IP address: ")
failed_attempts = int(input("Enter number of failed login attempts: "))
status_answer = input("Is the account Active or Inactive? ")

# Convert the Active/Inactive answer into a Boolean
if status_answer.strip().lower() == "active":
    account_active = True
else:
    account_active = False


# ---------------------------------------------------------------
# FEATURE 4: PASSWORD STRENGTH CHECKER (length only)
# ---------------------------------------------------------------
password_length = len(password)

if password_length < 8:
    password_strength = "WEAK"
elif password_length < 12:
    password_strength = "MODERATE"
else:
    password_strength = "STRONG"

# ---------------------------------------------------------------
# FEATURE 3: SECURITY THREAT DETECTION
# ---------------------------------------------------------------
# Float: how close the account is to the critical limit of 5 attempts
risk_percent = failed_attempts / 5 * 100

if account_active:
    status_text = "ACTIVE"
else:
    status_text = "INACTIVE"

# Login attempt findings
if failed_attempts == 0:
    login_finding = "[OK] No failed login attempts detected."
    login_finding_2 = ""
elif failed_attempts < 5:
    login_finding = "[LOW ALERT] Some failed login attempts detected."
    login_finding_2 = ""
else:
    login_finding = "[CRITICAL] Multiple failed login attempts!"
    login_finding_2 = "[WARNING] Possible brute-force attack detected."

# Account status finding
if account_active == False:
    status_finding = "[NOTICE] Account access is currently disabled."
elif failed_attempts < 5:
    status_finding = "[OK] No critical login threat detected."
else:
    status_finding = ""

# Final threat level and recommendation
if failed_attempts >= 5:
    threat_level = "HIGH"
    recommendation_1 = "Investigate the login activity and secure"
    recommendation_2 = "the account immediately."
elif account_active == False:
    threat_level = "ACCOUNT INACTIVE"
    recommendation_1 = "Keep the account disabled and confirm with"
    recommendation_2 = "the owner before re-enabling access."
elif failed_attempts > 0:
    threat_level = "MEDIUM"
    recommendation_1 = "Monitor the account for further failed"
    recommendation_2 = "login attempts."
else:
    threat_level = "LOW"
    recommendation_1 = "No action needed. Continue routine"
    recommendation_2 = "monitoring."

# Extra advice for weak passwords
if password_strength == "WEAK":
    password_note = "Also: the password is weak. Ask the user to change it."
else:
    password_note = ""

# ---------------------------------------------------------------
# FEATURE 5: SECURITY ANALYST REPORT
# (the password itself is never printed)
# ---------------------------------------------------------------
print()
print(line_double)
print("          CYBERGUARD SECURITY REPORT")
print(line_double)
print()
print("USER INFORMATION")
print(line_single)
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + status_text)
print()
print("SECURITY ANALYSIS")
print(line_single)
print("Password Assessment: " + password_strength)
print("Failed Login Attempts: " + str(failed_attempts))
print("Brute-Force Risk Score: " + str(risk_percent) + "%")
print()
print("THREAT DETECTION")
print(line_single)
print(login_finding)
if login_finding_2 != "":
    print(login_finding_2)
if status_finding != "":
    print(status_finding)
print()
print("FINAL SECURITY STATUS")
print(line_single)
print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")
print(recommendation_1)
print(recommendation_2)
if password_note != "":
    print(password_note)
print()
print(line_double)
print("          END OF SECURITY REPORT")
print(line_double)
