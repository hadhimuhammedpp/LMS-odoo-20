
# Learning Management

A custom Learning Management module developed for Odoo 20 to manage student enrollments, courses, scholarships, batches, and billing operations.

## Features

### Student Management
- Student records integrated with Odoo Contacts.
- Student information and enrollment tracking.
- Automatic enrollment reference generation.
- Enrollment status management.
- Enrollment validation and due-date handling.

### Course Management
- Course management using Odoo Products.
- Course fee integration.
- Education category-based course selection.

### Enrollment Management
- Student enrollment creation and confirmation.
- Enrollment lifecycle: Draft, Confirm, Done, and Cancel.
- Manager activities for enrollment review.
- Email notifications for completed enrollments.
- Batch assignment and capacity validation.

### Scholarship Management
- Scholarship applications linked to enrollments.
- Multi-stage approval workflow.
- Scholarship discount calculation.
- Approved scholarship discounts applied during invoicing.

### Batch Management
- Batch creation and course assignment.
- Enrollment allocation and capacity validation.
- Student and invoice smart buttons.
- Batch revenue tracking.
- Batch billing confirmation wizard.

### Accounting and Automation
- Customer invoice generation.
- Scholarship discount invoice lines.
- Invoice and payment status tracking.
- Scheduled invoice generation for eligible enrollments.
- Email notifications for invoice operations.

### Reporting
- Enrollment PDF reports.
- Scholarship PDF reports.
- Excel report exports.
- Date-based and record-based filtering.

## Technical Implementation

| Area | Technologies |
|---|---|
| Backend | Python |
| Framework | Odoo ORM |
| Database | PostgreSQL |
| Views | XML |
| Reports | QWeb PDF |
| Excel Export | XlsxWriter |
| Frontend | JavaScript |
| Security | Odoo Groups and Access Rights |
| Automation | Scheduled Actions |

## Odoo Dependencies

- base
- sale
- mail
- contacts
- crm
- account
- base_automation

## Installation

1. Place the `learning_management` directory inside an Odoo custom addons directory.
2. Add the custom addons path to the Odoo configuration file.
3. Restart the Odoo server.
4. Update the Apps list.
5. Search for **Learning Management Software**.
6. Install the module.

## Technical Concepts Demonstrated

- Custom model development.
- Many2one, One2many, and Many2many relationships.
- Computed fields and onchange methods.
- Constraints and validations.
- ORM operations and relational commands.
- Transient models and wizards.
- Access control and security groups.
- Scheduled actions and server actions.
- QWeb report development.
- SQL-based reporting.
- Custom HTTP controllers.
- JavaScript integration.

---

**Platform:** Odoo 20  
**Module:** `learning_management`  
**Category:** Education
