import unittest
import port_scanner

class UnitTests(unittest.TestCase):
    def test_open_ports(self):
        actual = port_scanner.get_open_ports("209.216.230.240", [440, 445])
        expected = [443]
        self.assertEqual(actual, expected, 'Expected open ports to be [443]')

    def test_open_ports_url(self):
        actual = port_scanner.get_open_ports("www.stackoverflow.com", [79, 82])
        expected = [80]
        self.assertEqual(actual, expected, 'Expected open ports to be [80]')

    def test_open_ports_verbose(self):
        actual = port_scanner.get_open_ports("scanme.nmap.org", [20, 80], True)
        expected = "Open ports for scanme.nmap.org (45.33.32.156)\nPORT     SERVICE\n22       ssh\n80       http"
        self.assertEqual(actual, expected, 'Expected verbose output to match')

    def test_open_ports_verbose_2(self):
        actual = port_scanner.get_open_ports("scanme.nmap.org", [142, 148], True)
        expected = "Open ports for scanme.nmap.org (45.33.32.156)\nPORT     SERVICE\n143      imap"
        self.assertEqual(actual, expected, 'Expected verbose output to match')

    def test_invalid_hostname(self):
        actual = port_scanner.get_open_ports("invalid", [1, 100])
        expected = "Error: Invalid hostname"
        self.assertEqual(actual, expected, 'Expected "Error: Invalid hostname"')