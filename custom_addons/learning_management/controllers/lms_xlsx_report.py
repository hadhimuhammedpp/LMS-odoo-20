import json
from odoo import http
from odoo.http import request
from odoo.tools import html_escape
from odoo.tools.safe_eval import datetime

class XLSXReportController(http.Controller):
    @http.route('/xlsx_reports',type='http',auth="user",methods=['POST'], csrf=False)

    def get_report_xlsx(self, model, options, output_format, report_name, **kw):
        report_obj = request.env[model].with_user(request.session.uid)
        options = json.loads(options)
        # try:
        if output_format == "xlsx":

            response = request.make_response(None, headers=[('content-Type',
                                                             'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                                                            ('Content-Disposition', f'attachment; filename="{report_name + str(datetime.date.today())}.xlsx"')])
            report_obj.get_xlsx_report(options,response)
            return response
        # except Exception as e:
        #     error={
        #         'code':200,
        #         'message':'Odoo Server Error',
        #         'data':str(e)
        #     }
        return request.make_response(html_escape(json.dumps(error)))
