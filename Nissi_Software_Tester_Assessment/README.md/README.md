# Nissi Software Tester Assessment

**Prepared by:** Shashank K S  
**Role:** Software Tester  
**Date:** 19 December 2026

## 1. Project Overview

This repository contains the software testing assessment completed for Nissi Engineering Solution Pvt. Ltd.

The assessment covers requirement analysis, manual testing, test case design, exploratory testing, bug reporting, API testing and Selenium automation.

## 2. Applications Tested

**Main Website:**  
https://practicesoftwaretesting.com/

**Buggy Website:**  
https://with-bugs.practicesoftwaretesting.com/

**API Testing Application:**  
https://practice.expandtesting.com/notes/app

## 3. Tools and Technologies

- Manual Testing
- Selenium WebDriver
- Python
- Microsoft Edge
- Postman
- REST API Testing
- Microsoft Word

## 4. Project Structure

```text
Nissi_Software_Tester_Assessment/
│
├── README.md
│
├── Requirement_Analysis/
│   └── Nissi_Requirement_Analysis.docx
│
├── Test_Cases/
│   └── Nissi_Test_Cases.docx
│
├── Bug_Reports/
│   └── Nissi_Bug_Report.docx
│
├── API_Testing/
│   ├── Nissi_API_Test_Cases.docx
│   ├── Nissi_API_Test_Results.docx
│   ├── Nissi_API_Testing.json
│   └── Nissi_Test_Environment.json
│
├── Automation/
│   └── Selenium_Automation/
│       ├── test_toolshop.py
│       └── automation_error.png
│
└── Screenshots/
    ├── Selenium_Execution_Results.png
    ├── Bug_Hunting_Final_Results.png
    └── API_Testing_Screenshots/
```

## 5. Requirement Analysis

Explored the application and documented:

- Functional requirements
- Non-functional requirements
- Assumptions
- Risks and challenges
- Open questions and clarifications
- Testing scope

## 6. Manual Testing

Designed 20 test cases covering positive, negative, boundary and edge scenarios.

**Execution Summary:**
## Manual Testing Summary
- Total Test Cases: 20
- Passed: 20
- Failed: 0
- Not Executed: 0

All 20 manual test cases were executed successfully on the Practice Software Testing website.

Detailed test cases and execution results are available in the Test_Cases folder.

## 7. Exploratory Testing and Bug Reporting

Documented 17 potential defects identified during exploratory testing.

Bug reports include:

- Bug title
- Steps to reproduce
- Expected result
- Actual result
- Severity
- Priority
- Evidence and observations

Some findings require retesting or requirement confirmation.

## 8. API Testing

**Tool Used:** Postman

Created and executed 17 API requests covering positive and negative scenarios.

**API Testing Coverage:**
- GET – Retrieve products and notes
- POST – User registration, login and note creation
- PUT – Update an existing note
- DELETE – Delete an existing note
- Invalid product and note IDs
- Invalid login credentials
- Missing authentication

**Execution Summary:**
- Total Requests: 17
- Executed: 17
- Passed: 17
- Failed: 0

The Update Note and Delete Note requests were successfully retested using a newly created note ID.

Postman collection, environment export, test cases and results are available in the API_Testing folder.

## 9. Selenium Automation

**Language:** Python  
**Framework:** Selenium WebDriver  
**Browser:** Microsoft Edge

Automated 10 test scenarios:

1. Homepage loading
2. Product search
3. Product details loading
4. Add product to cart
5. Open shopping cart
6. Verify product in cart
7. Verify product price
8. Verify cart total
9. Verify quantity field
10. Invalid product search

**Execution Result:** 10 test checks passed in the recorded execution.

The Selenium script and execution evidence are included in the Automation and Screenshots folders.

## 10. Conclusion

This project provided practical experience in requirement analysis, manual testing, exploratory testing, defect reporting, API testing and Selenium automation.

It demonstrates my understanding of software testing concepts and my ability to perform practical testing activities using industry-relevant tools.
