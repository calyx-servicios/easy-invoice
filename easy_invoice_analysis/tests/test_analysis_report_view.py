from odoo.tests.common import TransactionCase, at_install, post_install


@at_install(False)
@post_install(True)
class TestAnalysisReportView(TransactionCase):

    def test_filters_reach_base_tables(self):
        """ODOO_CU-2724: the report must not number, group nor sort every
        invoice line before applying the user's filters."""
        self.env.cr.execute("""
            EXPLAIN SELECT id FROM easy_invoice_analysis_report
            WHERE state IN ('open', 'paid') AND date >= '2026-01-01'
        """)
        plan = '\n'.join(row[0] for row in self.env.cr.fetchall())
        self.assertNotIn('WindowAgg', plan)
        self.assertNotIn('Group', plan)
        self.assertNotIn('Subquery Scan on easy_invoice_analysis_report', plan)
