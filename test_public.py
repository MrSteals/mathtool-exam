import subprocess
import sys
import unittest


def check(case, args, expected, stdin=""):
    result = subprocess.run([sys.executable, "main.py"] + args.split(),
                            input=stdin, text=True, capture_output=True, timeout=5)
    if expected is None:
        case.assertNotEqual(result.returncode, 0, result.stderr)
        return
    case.assertEqual(result.returncode, 0, result.stderr)
    lines = result.stdout.splitlines()
    targets = expected.splitlines()
    case.assertEqual(len(lines), len(targets), result.stdout)
    for i, line in enumerate(lines):
        actual = line.split()
        target = targets[i].split()
        case.assertEqual(len(actual), len(target), line)
        case.assertEqual(actual, target)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 3 1 4 2 --rank 3', '1 2 4 3\n1\n2 3')

    def test_case_02(self):
        check(self, '--values 2 2 2 --rank 1', '2 2 2\n2\n0 1')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 3 1 4 2 --rank 3 --finish', '1 2 4 3\n1\n2 3\n1 2\n3')

    def test_case_02(self):
        check(self, '--values 7 --rank 1 --finish', '7\n0\nFOUND 7\n0\n7')


if __name__ == "__main__":
    unittest.main()
