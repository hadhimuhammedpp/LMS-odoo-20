from odoo import models, fields, api
import io
import json
import xlsxwriter
from datetime import datetime,timedelta

class ScholarshipReportWizard(models.TransientModel):
    _name = 'scholarship.report.wizard'

    enrollment_ids=fields.Many2many('lms.enrollment', string='Enrollments')
    state = fields.Selection([('pending','Pending'),('confirmed','Confirmed'),
                              ('first approved','First Approved'),('fully approved','Fully Approved'),
                              ('rejected','Rejected')])
    today_date = fields.Date(string='Date', default=fields.Date.today())

    def print_scholarship_report(self):
        return self.env.ref('learning_management.scholarship_report_action').report_action(self, data=None)

    def action_print_xlsx(self):
        data = {
            'model': 'scholarship.report.wizard',
            'options': json.dumps({
                'wizard_id': self.id,
            }),
            'output_format': 'xlsx',
            'report_name': 'Scholarship Report',
        }
        return {
            'type': 'ir.actions.report',
            'report_type': 'xlsx',
            'data': data,
        }

    def get_xlsx_report(self,options,response):
        wizard = self.browse(options.get('wizard_id'))
        output = io.BytesIO()

        today_date=datetime.today().date()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('Scholarship Report')
        title_format = workbook.add_format({'bold': True,
                                            'font_size': 16,
                                            'align': 'center', })
        header_format = workbook.add_format({'bold': True,
                                             'border': 1,
                                             "align": "center",
                                             })
        cell_format = workbook.add_format({'border': 1,
                                           'align': 'center',
                                           })
        enrollment_ids = wizard.enrollment_ids.ids
        query = """ SELECT s.id                                    AS scholarship_id,
                           e.name                                  AS enrollment,
                           rp.name                                 AS student,
                           s.discount_amount                       AS discount_amount,
                           (pt.list_price - s.discount_amount)     AS amount_to_pay,
                           s.state                                 AS state
                    FROM lms_scholarship s
                             LEFT JOIN lms_enrollment e 
                                       ON s.enrollment_id = e.id
                             LEFT JOIN res_partner rp
                                       ON e.refference_id = rp.id
                             LEFT JOIN product_product pp
                                       ON e.course_id = pp.id
                             LEFT JOIN product_template pt
                                       ON pp.product_tmpl_id = pt.id """
        conditions = []
        params=[]

        if enrollment_ids and wizard.state:
            conditions.append("(s.enrollment_id IN %s OR s.state = %s)")
            params.append(tuple(enrollment_ids))
            params.append(wizard.state)
        elif enrollment_ids:
            conditions.append("s.enrollment_id IN %s")
            params.append(tuple(enrollment_ids))
        elif wizard.state:
            conditions.append("s.state = %s")
            params.append(wizard.state)

        if conditions:
            query += " WHERE "+" AND ".join(conditions)
        query += " ORDER BY s.id"
        self.env.cr.execute(query,tuple(params))
        scholarships = self.env.cr.dictfetchall()


        students = set(scholarship['student'] for scholarship in scholarships)
        if len(students) > 1:
            common_student = False
        else:
            common_student = ','.join(students)

        if common_student:
            total_columns=5
        else:
            total_columns=6
        last_column = total_columns-1

        sheet.merge_range('A1:F2','Scholarship Report',title_format)

        sheet.merge_range('A3:F3', f'Date: {today_date}', cell_format)

        if common_student:
            sheet.merge_range('A4:F4', f'Student: {common_student}', cell_format)

        headers=[
            'SL.No',
            'Enrollments',
            'Amount Applied',
            'Amount To Pay',
            'State'
        ]
        if not common_student:
            headers.insert(2,'Student')
        header_row=4


        for col, header in enumerate(headers):
            sheet.write(header_row, col, header, header_format)
        row=header_row + 1
        for index, scholarship in enumerate(scholarships, start=1):

            values = [index,scholarship['enrollment'] or '',scholarship['discount_amount'],
                      scholarship['amount_to_pay'], scholarship['state']]
            if not common_student:
                values.insert(2,scholarship['student'])



            for col, value in enumerate(values):
                sheet.write(row, col, value, cell_format)
            row=row+1
        sheet.set_column('A:A', 10)
        sheet.set_column('B:B', 20)
        if common_student:
            sheet.set_column('C:C', 18)
            sheet.set_column('D:D', 18)
            sheet.set_column('E:E', 20)
        else:
            sheet.set_column('C:C', 25)
            sheet.set_column('D:E', 18)
            sheet.set_column('F:F', 20)
        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()

