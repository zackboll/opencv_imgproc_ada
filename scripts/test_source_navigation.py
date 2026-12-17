"""Negative controls for the consumer's source-only authorization and exact markup."""

import json
import os
from pathlib import Path
import shutil
import tempfile
import tomllib
import unittest

from compare_enhancer_upgrade import compare_disabled
from install_released_gnatdoc import digest, verify
from qualify_shared_production import ROOT, final_semantics, source_workspace
from qualify_source_navigation import PIN, PAGES, authorization
from link_gnatdoc_types import CORE_ROOT


@unittest.skipUnless((ROOT / '_site' / PAGES['adb']).is_file(), 'requires source-enabled production site')
class SourceNavigationControls(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.site = self.root / 'site'
        shutil.copytree(ROOT / '_site', self.site)
        self.native = ROOT / 'obj/docs/native'
        self.policy = tomllib.loads((ROOT / 'docs/gnatdoc-enhancer.toml').read_text())['source_view']
        self.report = json.loads((ROOT / 'obj/docs/shared-qualification.json').read_text())['source_navigation']
        self.page = 'api/' + self.report['native_page']

    def check(self):
        return final_semantics(self.site, self.native, CORE_ROOT)

    def change(self, name, old, new, reason):
        path = self.site / name
        raw = path.read_bytes()
        self.assertIn(old, raw)
        path.write_bytes(raw.replace(old, new, 1))
        try:
            with self.assertRaisesRegex(ValueError, reason):
                self.check()
        finally:
            path.write_bytes(raw)

    def test_complete_publication(self):
        self.assertEqual(self.check()['source_navigation'], self.report)

    def test_missing_pages(self):
        for page in PAGES.values():
            with self.subTest(page=page):
                path = self.site / page
                path.rename(self.root / 'withheld')
                with self.assertRaisesRegex(ValueError, 'missing authorized source page'):
                    self.check()
                (self.root / 'withheld').rename(path)

    def test_unauthorized_files(self):
        for name in ('api/source/qualification-public/opencv-image_processing-internal.ads.html', 'extra.css'):
            with self.subTest(name=name):
                path = self.site / name
                path.write_text('not authorized')
                with self.assertRaisesRegex(ValueError, 'complete publication file inventory'):
                    self.check()
                path.unlink()

    def test_native_wrong_existing_or_swapped_overload_lines(self):
        for line in (203, 220):  # line 220 is the other Phase_Correlate overload
            self.change(self.page, b'.ads.html#L202"', f'.ads.html#L{line}"'.encode(),
                        'wrong native source destination.*Phase_Correlate')

    def test_fabricated_body_on_noncallable(self):
        constant = next(d for d in self.report['declarations'] if d['kind'] == 'constant')
        original = f'.ads.html#L{constant["line"]}">View specification</a>'.encode()
        self.change(self.page, original, original +
                    b' <a class="view-source" target="_top" href="source/qualification-public/'
                    b'opencv-image_processing.adb.html#L22">View body</a>', 'fabricated')

    def test_wrong_correspondence_and_broken_relative_link(self):
        self.change(PAGES['ads'], b'.adb.html#L6031', b'.adb.html#L6032', 'source correspondence')
        self.change(PAGES['adb'], b'.ads.html#L3544', b'.ads.html#L3545', 'source correspondence')
        self.change(PAGES['ads'], b'../../gnatdoc-source.css', b'../../../gnatdoc-source.css', 'head mismatch')

    def test_line_anchors_and_text(self):
        self.change(PAGES['adb'], b'id="L2"', b'id="L1"', 'missing, duplicate or unordered source line anchors')
        self.change(PAGES['adb'], b'id="L2"', b'id="other"', 'missing, duplicate or unordered source line anchors')
        self.change(PAGES['ads'], b'>with</span> Ada', b'>wish</span> Ada', 'changed source text')
        self.change(PAGES['ads'], b'class="ada-keyword">with', b'class="ada-number">with',
                    'corrupted syntax highlighting')
        self.change(PAGES['ads'], b'aria-label="Line 1"', b'aria-label="Line 1" onclick="evil()"',
                    'wrong source line permalink')

    def test_source_native_authorization(self):
        root = self.root / 'witness'
        (root / 'docs').mkdir(parents=True)
        (root / 'src').mkdir()
        for suffix in ('ads', 'adb'):
            name = 'src/opencv-image_processing.' + suffix
            shutil.copyfile(ROOT / name, root / name)
        p = root / PIN
        p.write_bytes((ROOT / PIN).read_bytes())
        authorization(root, self.policy, self.native)
        p.write_bytes(p.read_bytes() + b' ')
        with self.assertRaisesRegex(ValueError, 'authorization digest mismatch'):
            authorization(root, self.policy, self.native)
        pin = json.loads(p.read_bytes())
        next(iter(pin['bodies'].values()))['package'] = 'OpenCV.Other'
        p.write_text(json.dumps(pin))
        resealed = {**self.policy, 'native_manifest_sha256': digest(p.read_bytes())}
        with self.assertRaisesRegex(ValueError, 'package ownership'):
            authorization(root, resealed, self.native)
        p.write_bytes((ROOT / PIN).read_bytes())
        native = self.root / 'native'
        shutil.copytree(self.native, native)
        (native / 'api/gnatdoc.css').write_text('modified pristine CSS')
        with self.assertRaisesRegex(ValueError, 'pristine native files'):
            authorization(root, self.policy, native)
        body = root / 'src/opencv-image_processing.adb'
        body.write_bytes(body.read_bytes() + b'-- modified\n')
        with self.assertRaisesRegex(ValueError, 'source hash'):
            authorization(root, self.policy, self.native)

    def test_workspace_stages_only_authorized_owned_files(self):
        dest = source_workspace(ROOT, self.root / 'stage')
        self.assertEqual({p.name for p in (dest / 'qualification-public').iterdir()},
                         {'opencv-image_processing.ads', 'opencv-image_processing.adb'})


class ReleaseUpgradeControls(unittest.TestCase):
    def test_stale_installed_environment_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            environment = Path(tmp)
            archives = environment / 'approved-archives'
            archives.mkdir()
            (archives / 'ada_gnatdoc_enhancer-0.1.5-py3-none-any.whl').touch()
            with self.assertRaisesRegex(ValueError, 'stale environment'):
                verify(environment)

    @unittest.skipUnless(os.environ.get('SOURCE_BASELINE_SITE'), 'requires authentic v0.1.5 baseline')
    def test_disabled_version_only(self):
        baseline = Path(os.environ['SOURCE_BASELINE_SITE'])
        with tempfile.TemporaryDirectory() as tmp:
            candidate = Path(tmp) / 'disabled'
            shutil.copytree(baseline, candidate)
            receipt = candidate / 'api/presentation.json'
            original = receipt.read_bytes()
            receipt.write_bytes(original.replace(b'"0.1.5"', b'"0.1.9"', 1))
            compare_disabled(baseline, candidate)
            for version in (b'0.1.5', b'0.1.8'):
                with self.subTest(version=version), self.assertRaisesRegex(ValueError, 'disabled'):
                    receipt.write_bytes(original.replace(b'"0.1.5"', b'"' + version + b'"', 1))
                    compare_disabled(baseline, candidate)