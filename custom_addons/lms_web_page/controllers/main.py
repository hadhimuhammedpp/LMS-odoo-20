
# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request


class LMSWebsite(http.Controller):

    # LMS Homepage
    @http.route('/lms', type='http', auth='user', website=True)
    def lms_homepage(self, **kwargs):
        return request.render('lms_web_page.lms_homepage')

    # Enrollment Listing
    @http.route('/lms/enrollments', type='http', auth='user', website=True)
    def enrollment_list(self, **kwargs):

        enrollments = request.env['lms.enrollment'].search([])

        is_manager = request.env.user.has_group(
            'learning_management.group_lms_manager'
        )

        # Read billing results from the URL
        try:
            created_count = int(
                request.httprequest.args.get('created', 0)
            )
            skipped_count = int(
                request.httprequest.args.get('skipped', 0)
            )
        except (ValueError, TypeError):
            created_count = 0
            skipped_count = 0

        return request.render(
            'lms_web_page.enrollment_list_template',
            {
                'enrollments': enrollments,
                'is_manager': is_manager,
                'created_count': created_count,
                'skipped_count': skipped_count,
            }
        )

    # Run Billing Schedule
    @http.route(
        '/lms/enrollments/billing',
        type='http',
        auth='user',
        website=True,
        methods=['POST']
    )
    def run_billing_schedule(self, **post):

        # Only LMS Managers can run billing
        if not request.env.user.has_group(
            'learning_management.group_lms_manager'
        ):
            return request.redirect('/lms/enrollments')

        # Get selected enrollment IDs
        selected_ids = request.httprequest.form.getlist(
            'enrollment_ids'
        )

        try:
            enrollment_ids = [int(record_id) for record_id in selected_ids]
        except (ValueError, TypeError):
            return request.redirect('/lms/enrollments')

        if not enrollment_ids:
            return request.redirect('/lms/enrollments')

        # Get selected enrollment records
        enrollments = request.env['lms.enrollment'].browse(
            enrollment_ids
        ).exists()

        if not enrollments:
            return request.redirect('/lms/enrollments')

        # Check user's access to the records
        enrollments.check_access('read')

        # Generate invoices and get the result
        result = enrollments.generate_invoices()

        return request.redirect(
            '/lms/enrollments?created=%s&skipped=%s' % (
                result['created'],
                result['skipped']
            )
        )

    # Enrollment Creation Form
    @http.route(
        '/lms/enrollment/create',
        type='http',
        auth='user',
        website=True
    )
    def create_enrollment_form(self, **kwargs):

        students = request.env['res.partner'].search([
            ('is_student', '=', True)
        ])

        courses = request.env['product.product'].search([
            ('categ_id.name', '=', 'Education')
        ])

        return request.render(
            'lms_web_page.enrollment_create_template',
            {
                'students': students,
                'courses': courses,
            }
        )

    # Submit Enrollment
    @http.route(
        '/lms/enrollment/submit',
        type='http',
        auth='user',
        website=True,
        methods=['POST']
    )
    def submit_enrollment(self, **post):

        try:
            student_id = int(post.get('refference_id') or 0)
            course_id = int(post.get('course_id') or 0)
        except (ValueError, TypeError):
            return request.redirect('/lms/enrollment/create')

        student = request.env['res.partner'].search([
            ('id', '=', student_id),
            ('is_student', '=', True)
        ], limit=1)

        course = request.env['product.product'].search([
            ('id', '=', course_id),
            ('categ_id.name', '=', 'Education')
        ], limit=1)

        if not student or not course:
            return request.redirect('/lms/enrollment/create')

        request.env['lms.enrollment'].create({
            'refference_id': student.id,
            'course_id': course.id,
            'description': post.get('description'),
            'date': post.get('date'),
        })

        return request.redirect('/lms/enrollments')

    # Scholarship Listing
    @http.route(
        '/lms/scholarships',
        type='http',
        auth='user',
        website=True
    )
    def scholarship_list(self, **kwargs):

        scholarships = request.env['lms.scholarship'].search([])

        return request.render(
            'lms_web_page.scholarship_list_template',
            {
                'scholarships': scholarships,
            }
        )

    # Scholarship Creation Form
    @http.route(
        '/lms/scholarship/create',
        type='http',
        auth='user',
        website=True
    )
    def create_scholarship_form(self, **kwargs):

        enrollments = request.env['lms.enrollment'].search([])

        return request.render(
            'lms_web_page.scholarship_create_template',
            {
                'enrollments': enrollments,
            }
        )

    # Submit Scholarship
    @http.route(
        '/lms/scholarship/submit',
        type='http',
        auth='user',
        website=True,
        methods=['POST']
    )
    def submit_scholarship(self, **post):

        try:
            enrollment_id = int(post.get('enrollment_id') or 0)
            discount_amount = float(post.get('discount_amount') or 0)
        except (ValueError, TypeError):
            return request.redirect('/lms/scholarship/create')

        enrollment = request.env['lms.enrollment'].search([
            ('id', '=', enrollment_id)
        ], limit=1)

        if not enrollment:
            return request.redirect('/lms/scholarship/create')

        request.env['lms.scholarship'].create({
            'name': post.get('name'),
            'enrollment_id': enrollment.id,
            'discount_amount': discount_amount,
        })

        return request.redirect('/lms/scholarships')
