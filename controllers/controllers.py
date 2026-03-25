# -*- coding: utf-8 -*-
# from odoo import http


# class LoginBackground(http.Controller):
#     @http.route('/login_background/login_background', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/login_background/login_background/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('login_background.listing', {
#             'root': '/login_background/login_background',
#             'objects': http.request.env['login_background.login_background'].search([]),
#         })

#     @http.route('/login_background/login_background/objects/<model("login_background.login_background"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('login_background.object', {
#             'object': obj
#         })

