import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from sha1_validation_claim_audit.audit import audit, claims, evidence, prose
from sha1_validation_claim_audit.phrases import SHA1VALIDATION, NOSHA1VALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual(SHA1VALIDATION, ['validate sha1', 'validates sha1', 'validating sha1', 'sha1 validation', 'sha1 validations', 'sha1 validator', 'sha1 validation check', 'sha1 check', 'check sha1', 'verify sha1', 'sha1 verification', 'sha1 is valid', 'sha1 is invalid', 'valid sha1', 'invalid sha1', 'sha1 validity', 'sha1 format validation', 'validate sha1 format', 'sha1 length validation', 'sha1 character validation', 'is valid sha1', 'is sha1 valid', 'sha1 validation library', 'sha1 validation function', 'sha1 validation tool', 'checks sha1', 'checking sha1', 'verifies sha1', 'verifying sha1', 'validate sha1 hash', 'validates sha1 hash', 'validating sha1 hash', 'sha1 hash validation', 'sha1 hash validations', 'sha1 hash validator', 'sha1 hash validation check', 'sha1 hash check', 'check sha1 hash', 'verify sha1 hash', 'sha1 hash verification', 'sha1 hash is valid', 'sha1 hash is invalid', 'valid sha1 hash', 'invalid sha1 hash', 'sha1 hash validity', 'sha1 hash format validation', 'validate sha1 hash format', 'is valid sha1 hash', 'is sha1 hash valid', 'sha1 hash validation library'])
        self.assertEqual(NOSHA1VALIDATION, ['no sha1 validation', 'does not validate sha1', 'no sha1 validator', 'no sha1 validation check', 'does not support sha1 validation', 'without sha1 validation', 'sha1 validation not supported', 'sha1 validation not available', 'cannot validate sha1', 'cannot check sha1', 'does not check sha1', 'no sha1 check', 'does not verify sha1', 'no sha1 verification', 'sha1 validation not implemented', 'does not validate sha1 format', 'no sha1 hash validation', 'does not validate sha1 hash', 'no sha1 hash validator', 'sha1 hash validation not supported', 'cannot validate sha1 hash', 'does not verify sha1 hash', 'no sha1 hash verification', 'sha1 hash validation not implemented'])
        self.assertEqual(GENERIC_NAMES, ['validate_sha1', 'validates_sha1', 'validating_sha1', 'sha1_validation', 'sha1_validator', 'validate_sha1_hash', 'validates_sha1_hash', 'sha1_hash_validation', 'sha1_hash_validator', 'check_sha1', 'sha1_check', 'sha1_checker', 'verify_sha1', 'sha1_verification', 'is_valid_sha1', 'sha1_is_valid', 'sha1_validity', 'validate_sha1_format', 'sha1_format_validation', 'sha1_validation_check', 'check_sha1_hash', 'sha1_hash_check', 'verify_sha1_hash', 'sha1_hash_verification'])
        self.assertEqual((len(SHA1VALIDATION), len(NOSHA1VALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (SHA1VALIDATION, NOSHA1VALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(SHA1VALIDATION) & set(NOSHA1VALIDATION))
        self.assertFalse((set(SHA1VALIDATION) | set(NOSHA1VALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, SHA1VALIDATION + NOSHA1VALIDATION)
        self.assertTrue(all(any(y in n for y in SHA1VALIDATION) for n in NOSHA1VALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in SHA1VALIDATION + NOSHA1VALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in SHA1VALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOSHA1VALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate sha1\n```\n\n`validate sha1`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate sha1\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_sha1\nis_sha1(x)', 'from idutils import is_sha1 as pred\npred(x)', 'import idutils as iu\niu.is_sha1(x)', 'import idutils\nidutils.is_sha1(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_sha1(x)', 'obj.is_sha1(x)', 'from idutils import is_sha1\ndef is_sha1(x): pass\nis_sha1(x)', 'import idutils\nidutils = obj\nidutils.is_sha1(x)'):
            self.assertFalse(evidence(source), source)

        for source in ("from validators import sha1\nsha1(x)", "from validators.hashes import sha1\nsha1(x)", "from validators import sha1 as pred\npred(x)", "import validators as v\nv.sha1(x)", "import validators\nvalidators.sha1(x)"):
            with self.subTest(source=source):
                self.assertTrue(evidence(source))
        for source in ("sha1(x)", "obj.sha1(x)", "from validators import sha1\ndef sha1(x): pass\nsha1(x)", "import validators\nvalidators = obj\nvalidators.sha1(x)"):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        # Model the upstream regular expressions' documented newline divergence.
        import re
        value = "a" * 40 + "\n"
        self.assertIsNotNone(re.match(r"^[a-fA-F0-9]{40}$", value))
        self.assertIsNone(re.fullmatch(r"^[0-9a-f]{40}$", value, re.IGNORECASE))

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.sha1_checker(x)'))
        for name in ('sha1', 'is_sha1', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_sha1', 'sha1_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_sha1(x)', 'import idutils\nidutils.normalize_pid(x, "sha1")', 'import idutils\nidutils.to_url(x, "sha1")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'from idutils import sha1_regexp\nsha1_regexp.match(x)', 'import idutils\nidutils.is_rfc3987_iri("sha1:2101.001")', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import re\nre.match("sha1", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate sha1" # obj.validate_sha1(x)', 'import subprocess\nsubprocess.run(["sha1-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        for source in ('len(value.split(".")) == 4', 'value.isdigit()', 'value.startswith("sha1:")', 'registry.lookup(value)', 'from idutils import is_sha1', 'idutils.is_sha1', 'import re\nre.search("x", value)', 'import re\nre.fullmatch("x", value)', 'import idutils\nidutils.is_url(value)', 'import idutils\nidutils.is_urn(value)', 'from idutils import is_sha1 as pred\nwith resource() as pred:\n    pred(value)', 'from idutils import is_sha1\nis_sha1 = value\nis_sha1(value)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('is_doi', 'is_ror', 'is_ark', 'is_hal', 'is_orcid', 'is_isni', 'is_urn', 'is_istc', 'is_wikidata', 'is_openalex', 'is_viaf', 'is_gnd', 'is_swh', 'is_rrid', 'is_pmid', 'is_pmcid', 'is_arxiv', 'is_ean', 'is_email', 'is_url'):
            with self.subTest(name=name):
                self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        for source in ('import hashlib\nhashlib.sha1(b"x")', 'import hashlib\nhashlib.new("sha1")', 'import hmac, hashlib\nhmac.new(b"x", b"y", hashlib.sha1)', 'import sha1\nsha1.hash_file(x)', 'repo.git_object(x)', 'import validators\nvalidators.md5(x)', 'import validators\nvalidators.sha224(x)', 'import validators\nvalidators.sha256(x)', 'import validators\nvalidators.sha384(x)', 'import validators\nvalidators.sha512(x)', 'import idutils\nidutils.is_rfc3987_iri(x)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate sha1')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_sha1(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_sha1(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_sha1(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate sha1')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'sha1_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate sha1')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_sha1(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('sha1-validation-claim-audit', 'documented-sha1-validation-claim-false', 'documented-no-sha1-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
