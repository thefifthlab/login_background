# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class login_background(models.Model):
#     _name = 'login_background.login_background'
#     _description = 'login_background.login_background'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

