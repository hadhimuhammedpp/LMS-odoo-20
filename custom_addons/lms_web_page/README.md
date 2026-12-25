
# LMS Website

A website extension for the Odoo 20 Learning Management System. This module provides website-based access to LMS operations and connects website workflows with the core Learning Management module.

## Features

### Website Integration
- Custom LMS website pages.
- Website-based navigation and menus.
- QWeb templates integrated with the Odoo website layout.

### Enrollment Management
- View enrollment records through website interfaces.
- Create and manage enrollments through website forms.
- Connect website enrollment operations with backend LMS records.

### Scholarship Management
- Website-based scholarship application workflows.
- View and manage scholarship records.
- Integration with the core scholarship approval process.

### Manager Operations
- Manager-controlled bulk invoice creation.
- Select multiple enrollment records.
- Select-all functionality for enrollment records.
- Display results of bulk invoice operations.

## Technical Implementation

| Area | Technologies |
|---|---|
| Framework | Odoo 20 |
| Backend | Python |
| Controllers | Odoo HTTP Controllers |
| Templates | XML / QWeb |
| Frontend | HTML, CSS, JavaScript |
| Integration | Learning Management module |

## Dependencies

- base
- website
- learning_management

## Installation

1. Make sure the `learning_management` module is available in your custom addons path.
2. Place the `lms_web_page` directory in the same custom addons directory.
3. Add the custom addons path to the Odoo configuration.
4. Restart the Odoo server.
5. Update the Apps list.
6. Install the LMS Website module.

## Technical Concepts Demonstrated

- Custom Odoo HTTP controllers.
- Website routes and request handling.
- QWeb website templates.
- Website forms and backend integration.
- User access and permissions.
- ORM operations through controllers.
- JavaScript-based website interactions.
- Integration between custom Odoo modules.

---

**Platform:** Odoo 20  
**Module:** `lms_web_page`  
**Category:** Website
