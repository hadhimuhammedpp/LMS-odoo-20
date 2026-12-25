from odoo import models, fields, api
import io
import json
import xlsxwriter

class LmsReportWizard(models.TransientModel):
    _name = 'lms.report.wizard'

    enrollment_ids = fields.Many2many('lms.enrollment', string='Enrollments')
    period = fields.Date(string='Period')
    date_end=fields.Date(string='End Date')
    today_date = fields.Date(string='Date', default=fields.Date.today())

    def print_lms_report(self):
        return self.env.ref('learning_management.lms_report_action').report_action(self, data=None)

    def action_print_xlsx(self):
        data = {
            'model': 'lms.report.wizard',
            'options': json.dumps({
                'wizard_id': self.id,
            }),
            'output_format': 'xlsx',
            'report_name': "LMS Report",
        }
        return{
            'type': 'ir.actions.report',
            'report_type': 'xlsx',
            'data': data,
        }

    def get_xlsx_report(self, options, response):
        options = json.loads(options) if isinstance(options, str) else options
        wizard = self.browse(options.get('wizard_id'))

        common_state = False
        enrollments=[]

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output,{'in_memory': True})
        sheet = workbook.add_worksheet('LMS Report')

        title_format = workbook.add_format({'bold':True,
                                            'border': 1,
                                            'font_size': 18,
                                            'align': 'center',})
        header_format = workbook.add_format({'bold':True,
                                             'border': 1,
                                             "align": "center",
                                             })
        cell_format = workbook.add_format({'border':1,
                                           'align':'center',
                                           })
        query = """ SELECT e.id,
                           e.name,
                           rp.name                            AS student,
                           pt.name ->>'en_US'                 AS course,
                           e.course_fee,
                           e.state,
                           EXISTS
                               (SELECT 1
                                FROM lms_scholarship s
                                WHERE s.enrollment_id = e.id) AS scholarship_applied
                    FROM lms_enrollment e
                             LEFT JOIN res_partner rp
                                       ON e.refference_id = rp.id
                             LEFT JOIN product_product pp
                                       ON e.course_id = pp.id
                             LEFT JOIN product_template pt
                                       ON pp.product_tmpl_id = pt.id"""


        conditions = []
        params = []
        selected_ids = wizard.enrollment_ids.ids



        if wizard.period and wizard.date_end:
            date_condition = """(e.date>= %s AND e.date <= %s)"""
            if selected_ids:
                conditions.append(f"({date_condition} OR e.id IN %s)")
                params.extend([wizard.period,wizard.date_end, tuple(selected_ids)])
            else:
                conditions.append(date_condition)
                params.extend([wizard.period,wizard.date_end])
        elif wizard.period:
            date_condition = "e.date = %s"
            if selected_ids:
                conditions.append(f"({date_condition} OR e.id IN %s)")
                params.extend([wizard.period,tuple(selected_ids)])
            else:
                conditions.append(date_condition)
                params.append(wizard.period)
        elif selected_ids:
            conditions.append("e.id IN %s")
            params.append(tuple(selected_ids))
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query +=" ORDER BY e.id"
        self.env.cr.execute(query, tuple(params))
        enrollments = self.env.cr.dictfetchall()

        states = set(enrollment['state'] for enrollment in enrollments)

        if len(states) > 1:
            common_state = False
        else:
            common_state=','.join(states)

        sheet.merge_range('A1:G2','LMS Report',title_format)

        a= f"{wizard.today_date.strftime('%d/%m/%Y')}"
        sheet.merge_range('A3:G3', f'Date: {a}', cell_format)

        if wizard.period and wizard.date_end:
            period = (f"{wizard.period.strftime('%d/%m/%Y')} to {wizard.date_end.strftime('%d/%m/%Y')}")
        elif wizard.period:
            period = wizard.period.strftime('%d/%m/%Y')

        else:
            period = 'All Dates'
        sheet.merge_range('A4:G4', f'Report Period: {period}', cell_format)

        if common_state:
            sheet.merge_range('A5:G5', f'State: {common_state}', cell_format)
            header_row = 5
        else:
            header_row = 4

        headers = [
            'SL.No',
            'Name',
            'Student',
            'Course',
            'Amount',
            'Scholarship Applied'
        ]
        if not common_state:
            headers.append('State')

        for col, header in enumerate(headers):
            sheet.write(header_row, col, header, header_format)

        row = header_row + 1
        for index, enrollment in enumerate(enrollments, start=1):
            values = [index, enrollment['name'] or '', enrollment['student'],enrollment['course'],enrollment['course_fee'],
                      'Yes' if enrollment['scholarship_applied'] else 'No']
            if not common_state:
                values.append(enrollment['state'])

            for col, value in enumerate(values):
                sheet.write(row, col, value, cell_format)
            row += 1
        sheet.set_column('A:A', 10)
        sheet.set_column('B:B', 20)
        sheet.set_column('C:D', 25)
        sheet.set_column('E:E', 15)
        sheet.set_column('F:F', 22)
        if not common_state:
            sheet.set_column('G:G', 18)
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()










