
# LMS – Learning Management System for Odoo 20

A custom Learning Management System built using Odoo 20. This project contains two interconnected modules for managing student enrollments, courses, scholarships, and website-based LMS operations.

## Modules

### 1. Learning Management (`learning_management`)

The core backend module for managing LMS operations.

**Features:**
- Student enrollment management.
- Course management using Odoo products.
- Automatic enrollment reference generation.
- Enrollment due-date calculation.
- Scholarship application and approval workflow.
- Batch management.
- PDF reports for enrollments and scholarships.
- Excel report exports.
- Date-based and record-based report filtering.

### 2. LMS Website (`lms_web_page`)

An additional website module that extends the core Learning Management module.

**Features:**
- LMS website pages.
- Website-based enrollment management.
- Scholarship application management.
- Portal and internal user workflows.
- Manager-controlled bulk invoice creation.
- Select-all functionality for enrollment records.

## Technology Stack

- Odoo 20
- Python
- PostgreSQL
- XML
- QWeb
- JavaScript
- HTML
- CSS
- SQL

## Project Structure

```text
LMS-Odoo-20/
│
├── README.md
│
└── custom_addons/
    │
    ├── learning_management/
    │
    └── lms_web_page/
```

## Module Dependency

```text
learning_management
        ↑
    lms_web_page
```

The `lms_web_page` module depends on `learning_management`.

## Installation

1. Make sure Odoo 20 and PostgreSQL are installed and configured.
2. Place the `custom_addons` directory in a location accessible to your Odoo installation.
3. Add the directory to the `addons_path` in your Odoo configuration.
4. Restart the Odoo server.
5. Open your Odoo database.
6. Update the Apps list.
7. Install `Learning Management`.
8. Install `LMS Web Page`.

## Project Purpose

This project demonstrates practical Odoo development concepts, including:

- Custom Odoo module development.
- ORM models and relationships.
- Business logic and validations.
- Security and access control.
- Wizards and reporting.
- SQL-based data retrieval.
- PDF and Excel report generation.
- Website controllers and QWeb templates.
- JavaScript-based website interactions.

---

**Platform:** Odoo 20  
**Project Type:** Custom ERP Application  
**Modules:** Learning Management and LMS Website
