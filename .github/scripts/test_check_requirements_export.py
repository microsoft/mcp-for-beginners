"""Regressions for the frozen requirements export gate."""

import unittest

from check_requirements_export import check


class ExportTests(unittest.TestCase):
    def test_comments_line_endings_and_indentation_do_not_change_requirements(self):
        check("# Generated on Windows\r\npackage==1.0 \\\r\n  --hash=sha256:abc\r\n",
              "package==1.0 \\\n    --hash=sha256:abc\n# via a dependency\n")

    def test_stale_version_hash_marker_or_missing_package_fails(self):
        committed = 'package==1.0 ; python_version >= "3.13" \\\n  --hash=sha256:abc\n'
        for exported in (
            committed.replace("1.0", "1.1"),
            committed.replace("sha256:abc", "sha256:def"),
            committed.replace('>= "3.13"', '>= "3.14"'),
            committed + "other==2.0 --hash=sha256:def\n",
        ):
            with self.subTest(exported=exported):
                with self.assertRaisesRegex(ValueError, "differs"):
                    check(committed, exported)

    def test_empty_export_fails_even_when_committed_file_is_empty(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            check("", "# no packages\n")


if __name__ == "__main__":
    unittest.main()
