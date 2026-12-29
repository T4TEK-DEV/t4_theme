# -*- coding: utf-8 -*-
"""Vá session_info có hiệu lực cho CẢ tiến trình Odoo, không riêng một database.

Một tiến trình phục vụ nhiều database: chỉ cần một database cài t4_theme là
database khác (không cài) cũng chạy qua bản vá, đọc cột không tồn tại và ghi
ERROR ở mỗi lần tải trang (29/12/2026, 13 database chung container).
"""
from unittest.mock import patch

from odoo.tests import HttpCase, tagged


@tagged('post_install', '-at_install')
class TestSessionInfoIsolation(HttpCase):

    def _session_info(self):
        self.authenticate('admin', 'admin')
        return self.make_jsonrpc_request('/web/session/get_session_info')

    def test_installed_database_gets_theme_keys(self):
        self.assertTrue(self._session_info().get('t4_theme_loaded'))

    def test_database_without_theme_is_untouched(self):
        modules = self.env.registry._init_modules - {'t4_theme'}
        with patch.object(self.env.registry, '_init_modules', modules):
            info = self._session_info()
        self.assertFalse([k for k in info if k.startswith('t4_')])
        self.assertNotIn('sidebar_type', info)
