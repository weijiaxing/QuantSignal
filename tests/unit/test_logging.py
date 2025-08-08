import glob, os, time
from core.storage.logging import SignalLogger

def test_logging_dated_paths(tmp_path):
    base = tmp_path / "logs"
    lg = SignalLogger(str(base))
    now = int(time.time()*1000)
    lg.log('US','QQQ',{'ts':now,'status':'passed'})
    files = glob.glob(str(base / 'signals' / '*' / '*' / '*' / 'US' / 'QQQ.jsonl'))
    assert files
