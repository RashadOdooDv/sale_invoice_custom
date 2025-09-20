{
    'name': "Sale Invoice Custom",
    'version': '1.0',
    'author': "Mohamed Rashad",
    'depends': ['base','sale', 'account'],
    'data': [
        'views/sale_order_view.xml',
        'views/account_move_view.xml',
        'reports/invoice_report.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
