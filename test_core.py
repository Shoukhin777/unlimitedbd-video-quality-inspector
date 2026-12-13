# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_pass(self):
        self.assertTrue(run(E)["format_pass"])
    def test_dimensions(self):
        d=copy.deepcopy(E);d["observed"]["width"]=640;self.assertFalse(run(d)["format_pass"])
    def test_audio(self):
        d=copy.deepcopy(E);d["observed"]["has_audio"]=False;self.assertIn("audio_missing",run(d)["issues"])
    def test_freeze(self):
        d=copy.deepcopy(E);d["observed"]["freeze_events"]=1;self.assertTrue(run(d)["manual_review"]);self.assertTrue(run(d)["format_pass"])
    def test_duration(self):
        d=copy.deepcopy(E);d["observed"]["seconds"]=3;self.assertIn("duration_mismatch",run(d)["issues"])
    def test_adapter(self):
        from core import analyze
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);v=p/"demo.mp4";v.write_bytes(b"fixture");f=p/"ffmpeg";f.touch();q=p/"ffprobe";q.touch();probe={"format":{"duration":"2"},"streams":[{"codec_type":"video","width":320,"height":240},{"codec_type":"audio"}]}
            with patch("core.subprocess.run",side_effect=[MagicMock(stdout=json.dumps(probe).encode()),MagicMock(stderr=b"freeze_start: 0"),MagicMock(stderr=b"silence_start: 0")]):self.assertTrue(analyze(E,v,q,f)["manual_review"])
