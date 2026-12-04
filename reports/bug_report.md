
# Software Defect Report

## Bug ID: BUG-001

### Title
Login system accepts an incorrect password.

### Module
User Authentication

### Severity
Critical

### Priority
High

### Environment
- Application Version: 1.0
- Browser: Google Chrome
- Operating System: Windows
- Framework: Flask

### Steps to Reproduce
1. Open the login application.
2. Enter "admin" as the username.
3. Enter "99999" as the password.
4. Click the Login button.

### Expected Result
The system should reject the credentials and display
an invalid username or password message.

### Actual Result
To be confirmed through test execution.

### Root Cause
The authentication condition validates the username
but does not compare the entered password with the
valid password.

### Affected Test Cases
- TC-02
- TC-08

### Status
Pending confirmation

### Recommended Solution
Validate both username and password before
allowing successful login.
