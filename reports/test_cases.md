
# Login System Test Cases

## Test Environment

- Application: Flask Login System
- Browser: Google Chrome
- Testing Type: Functional Testing
- Valid Username: admin
- Valid Password: 12345

## Test Cases

| ID | Username | Password | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-01 | admin | 12345 | Login successful | Pending | Pending |
| TC-02 | admin | 99999 | Login failed | Pending | Pending |
| TC-03 | user | 12345 | Login failed | Pending | Pending |
| TC-04 | admin | Empty | Login failed | Pending | Pending |
| TC-05 | Empty | 12345 | Login failed | Pending | Pending |
| TC-06 | Empty | Empty | Login failed | Pending | Pending |
| TC-07 | ADMIN | 12345 | Login failed | Pending | Pending |
| TC-08 | admin | abcde | Login failed | Pending | Pending |
