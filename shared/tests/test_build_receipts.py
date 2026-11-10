"""Focused regressions for stale PDFs and failed builds; no presentation-copy tests."""
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_support import ROOT, VerificationError, compile_document, digest, validate_receipt


def png_bytes(red, green, blue):
    def chunk(kind, body):
        return struct.pack('!I', len(body)) + kind + body + struct.pack('!I', zlib.crc32(kind + body) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('!2I5B', 1, 1, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes([0, red, green, blue]))) + chunk(b'IEND', b'')


class BuildReceiptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        storage = ROOT / 'shared/artifacts/receipt-tests'
        storage.mkdir(parents=True, exist_ok=True)
        cls.storage = tempfile.TemporaryDirectory(prefix='run-', dir=storage)
        cls.addClassCleanup(cls.storage.cleanup)
        cls.base = Path(cls.storage.name) / 'baseline'
        shutil.copytree(ROOT / 'shared/fonts', cls.base / 'shared/fonts')
        (cls.base / 'fixture/source').mkdir(parents=True)
        (cls.base / 'fixture/assets').mkdir()
        (cls.base / 'shared/style.tex').write_text(r'''\usepackage{fontspec}
\setsansfont{SourceSansPro-Regular.otf}[Path=shared/fonts/,BoldFont=SourceSansPro-Semibold.otf]
\setbeamertemplate{navigation symbols}{}
''')
        (cls.base / 'fixture/source/deck.tex').write_text(r'''\documentclass[aspectratio=169]{beamer}
\input{shared/style.tex}
\begin{document}
\begin{frame}{Original fixture title}
A source-to-output receipt example.\par
\includegraphics[width=10mm]{fixture/assets/swatch.png}
\end{frame}
\end{document}
''')
        (cls.base / 'fixture/assets/swatch.png').write_bytes(png_bytes(40, 80, 120))
        cls.compile(cls.base)

    @staticmethod
    def compile(root):
        return compile_document(root, 'fixture', root / 'fixture/source/deck.tex', root / 'fixture.pdf', root / 'fixture/verification/build-receipt.json', root / 'fixture/artifacts/build')

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='case-', dir=self.storage.name)
        self.root = Path(self.temp.name) / 'repo'
        shutil.copytree(self.base, self.root)
        self.receipt = self.root / 'fixture/verification/build-receipt.json'

    def tearDown(self):
        self.temp.cleanup()

    def test_source_export_does_not_inherit_parent_git_revision(self):
        self.assertFalse((self.root / '.git').exists())
        record = json.loads(self.receipt.read_text())
        self.assertIsNone(record['source_revision_if_available'])

    def test_unchanged_build_and_unrelated_note_pass(self):
        validate_receipt(self.root, self.receipt)
        (self.root / 'shared/notes.md').write_text('# A normal repository entry point\n')
        validate_receipt(self.root, self.receipt)

    def test_included_history_source_is_bound(self):
        history = self.root / 'fixture/history'
        history.mkdir()
        detail = history / 'caption.tex'
        detail.write_text('A retained caption.\n')
        source = self.root / 'fixture/source/deck.tex'
        source.write_text(source.read_text().replace('A source-to-output receipt example.', r'\input{fixture/history/caption.tex}'))
        record = self.compile(self.root)
        self.assertIn('fixture/history/caption.tex', record['inputs'])
        detail.write_text('A changed retained caption.\n')
        with self.assertRaisesRegex(VerificationError, 'Stale output.*caption.tex'):
            validate_receipt(self.root, self.receipt)

    def test_ignored_artifact_input_is_rejected(self):
        before_pdf, before_receipt = digest(self.root / 'fixture.pdf'), self.receipt.read_bytes()
        cached_image = self.root / 'fixture/artifacts/cached-swatch.png'
        cached_image.write_bytes(png_bytes(80, 90, 100))
        source = self.root / 'fixture/source/deck.tex'
        source.write_text(source.read_text().replace('fixture/assets/swatch.png', 'fixture/artifacts/cached-swatch.png'))
        with self.assertRaisesRegex(VerificationError, 'Rendering input is in ignored artifacts'):
            self.compile(self.root)
        self.assertEqual(digest(self.root / 'fixture.pdf'), before_pdf)
        self.assertEqual(self.receipt.read_bytes(), before_receipt)

    def test_source_edit_requires_rebuild_then_passes(self):
        source = self.root / 'fixture/source/deck.tex'
        source.write_text(source.read_text().replace('Original fixture title', 'Changed fixture title'))
        with self.assertRaisesRegex(VerificationError, 'Stale output.*input changed'):
            validate_receipt(self.root, self.receipt)
        self.compile(self.root)
        validate_receipt(self.root, self.receipt)

    def test_used_image_edit_requires_rebuild_then_passes(self):
        (self.root / 'fixture/assets/swatch.png').write_bytes(png_bytes(180, 90, 20))
        with self.assertRaisesRegex(VerificationError, 'Stale output.*swatch.png'):
            validate_receipt(self.root, self.receipt)
        self.compile(self.root)
        validate_receipt(self.root, self.receipt)

    def test_pdf_edit_is_rejected(self):
        with (self.root / 'fixture.pdf').open('ab') as stream:
            stream.write(b'\n% unrecorded output edit\n')
        with self.assertRaisesRegex(VerificationError, 'PDF differs'):
            validate_receipt(self.root, self.receipt)

    def test_font_binaries_are_bound_even_when_xetex_recorder_omits_them(self):
        record = json.loads(self.receipt.read_text())
        self.assertIn('shared/fonts/SourceSansPro-Regular.otf', record['inputs'])
        self.assertIn('shared/fonts/FiraMono-Medium.otf', record['inputs'])
        with (self.root / 'shared/fonts/SourceSansPro-Regular.otf').open('ab') as stream:
            stream.write(b'changed font bytes')
        with self.assertRaisesRegex(VerificationError, 'Stale output.*SourceSansPro-Regular.otf'):
            validate_receipt(self.root, self.receipt)

    def test_missing_included_source_is_rejected(self):
        (self.root / 'fixture/source/deck.tex').unlink()
        with self.assertRaisesRegex(VerificationError, 'required input is missing'):
            validate_receipt(self.root, self.receipt)

    def test_failed_compile_does_not_replace_pdf_or_success_receipt(self):
        before_pdf, before_receipt = digest(self.root / 'fixture.pdf'), self.receipt.read_bytes()
        with (self.root / 'fixture/source/deck.tex').open('a') as stream:
            stream.write('\n')
        source = self.root / 'fixture/source/deck.tex'
        source.write_text(source.read_text().replace('A source-to-output', r'\CommandThatDoesNotExist A source-to-output'))
        with self.assertRaisesRegex(VerificationError, 'Build failed'):
            self.compile(self.root)
        self.assertEqual(digest(self.root / 'fixture.pdf'), before_pdf)
        self.assertEqual(self.receipt.read_bytes(), before_receipt)

    def test_edit_during_compile_is_rejected_before_publishing(self):
        before_pdf, before_receipt = digest(self.root / 'fixture.pdf'), self.receipt.read_bytes()
        original_run = subprocess.run
        source = self.root / 'fixture/source/deck.tex'
        def changing_run(args, *rest, **kwargs):
            result = original_run(args, *rest, **kwargs)
            if args[0] == 'latexmk':
                source.write_text(source.read_text().replace('Original fixture title', 'Edited while compiler ran'))
            return result
        with mock.patch('build_support.subprocess.run', side_effect=changing_run):
            with self.assertRaisesRegex(VerificationError, 'changed during the build'):
                self.compile(self.root)
        self.assertEqual(digest(self.root / 'fixture.pdf'), before_pdf)
        self.assertEqual(self.receipt.read_bytes(), before_receipt)

    def test_optimized_python_keeps_stale_checks(self):
        (self.root / 'fixture/assets/swatch.png').write_bytes(png_bytes(0, 0, 0))
        code = 'from pathlib import Path;from build_support import validate_receipt;import sys;validate_receipt(Path(sys.argv[1]),Path(sys.argv[2]))'
        env = os.environ.copy(); env['PYTHONPATH'] = str(ROOT / 'shared')
        result = subprocess.run([sys.executable, '-O', '-c', code, str(self.root), str(self.receipt)], env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Stale output', result.stderr)


    def test_receipt_publication_failure_restores_previous_pair(self):
        before_pdf = digest(self.root / 'fixture.pdf')
        before_receipt = self.receipt.read_bytes()
        from build_support import publish_pair
        candidate = self.root / 'fixture/artifacts/new-output.pdf'
        candidate.write_bytes(b'a candidate output')
        with mock.patch('build_support.atomic_json', side_effect=OSError('receipt write failed')):
            with self.assertRaisesRegex(OSError, 'receipt write failed'):
                publish_pair(self.root / 'fixture.pdf', self.receipt, candidate, {})
        self.assertEqual(digest(self.root / 'fixture.pdf'), before_pdf)
        self.assertEqual(self.receipt.read_bytes(), before_receipt)

    def test_unincluded_image_does_not_invalidate_pdf(self):
        (self.root / 'fixture/assets/unused.png').write_bytes(png_bytes(255, 0, 0))
        validate_receipt(self.root, self.receipt)


if __name__ == '__main__':
    unittest.main()
