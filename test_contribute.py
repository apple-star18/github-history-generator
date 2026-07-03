import unittest
import contribute
from datetime import datetime
from datetime import timedelta
from subprocess import check_output


class TestContribute(unittest.TestCase):

    def test_arguments(self):
        args = contribute.arguments(['-nw'])
        self.assertTrue(args.no_weekends)
        self.assertEqual(args.max_commits, 10)
        self.assertTrue(1 <= contribute.contributions_per_day(args) <= 20)

    def test_no_weekend_aliases(self):
        for flag in ['--no_weekend', '--no-weekend', '--no-weekends']:
            args = contribute.arguments([flag])
            self.assertTrue(args.no_weekends)

    def test_contributions_per_day(self):
        args = contribute.arguments(['-nw'])
        self.assertTrue(1 <= contribute.contributions_per_day(args) <= 20)

    def test_explicit_date_range(self):
        args = contribute.arguments(['--start_date=2025-01-01',
                                     '--period=30'])
        start_date, period = contribute.date_range(
            args,
            datetime(2026, 7, 3, 12, 34, 56)
        )
        self.assertEqual(start_date, datetime(2025, 1, 1, 20, 0))
        self.assertEqual(period, 30)
        self.assertEqual(start_date + timedelta(days=period - 1),
                         datetime(2025, 1, 30, 20, 0))

    def test_legacy_date_range(self):
        args = contribute.arguments([])
        start_date, period = contribute.date_range(
            args,
            datetime(2026, 7, 3, 12, 34, 56)
        )
        self.assertEqual(start_date, datetime(2025, 7, 3, 20, 0))
        self.assertEqual(period, 365)

    def test_commits(self):
        contribute.NUM = 11   # limiting the number only for unittesting
        contribute.main(['-nw',
                         '--user_name=sampleusername',
                         '--user_email=your-username@users.noreply.github.com',
                         '-mc=12',
                         '-fr=82',
                         '-db=10',
                         '-da=15'])
        self.assertTrue(1 <= int(check_output(
            ['git',
             'rev-list',
             '--count',
             'HEAD']
        ).decode('utf-8')) <= 20*(10 + 15))
