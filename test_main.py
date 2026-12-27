import unittest
from unittest.mock import mock_open, patch

import main


class UpdateIntervalTests(unittest.TestCase):
    def setUp(self):
        connector = patch('main.PowerDnsConnector')
        self.connector = connector.start()
        self.addCleanup(connector.stop)
        self.connector.return_value.get_optionals_parameters.return_value = []

    def assert_first_sleep(self, argv, expected):
        with patch('main.sys.argv', argv), \
                patch('main.get_public_ip', return_value=''), \
                patch('main.get_public_ipv6', return_value=''), \
                patch('main.time.sleep', side_effect=StopIteration) as sleep:
            with self.assertRaises(StopIteration):
                main.main()
            sleep.assert_called_once_with(expected)

    def test_default_is_five_minutes(self):
        self.assert_first_sleep(['main.py', '--type=power_dns'], 300)

    def test_command_line_interval(self):
        self.assert_first_sleep(['main.py', '--type=power_dns', '--update-interval=60'], 60)

    def test_config_file_interval(self):
        config = 'type=power_dns\nupdate-interval=900\n'
        with patch('builtins.open', mock_open(read_data=config)):
            self.assert_first_sleep(['main.py'], 900)

    def test_invalid_interval_exits_before_connecting(self):
        for value in ('', '0', '-1', '1.5', 'soon'):
            argv = ['main.py', '--type=power_dns', '--update-interval=' + value]
            with self.subTest(value=value), patch('main.sys.argv', argv), \
                    patch('main.get_public_ip', side_effect=AssertionError), \
                    self.assertRaisesRegex(SystemExit, 'update-interval'):
                main.main()
        self.connector.assert_not_called()
