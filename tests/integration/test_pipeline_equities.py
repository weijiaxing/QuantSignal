import glob
from apps.worker.main import main

def test_pipeline_generates_logs():
    main()
    files = glob.glob('data/logs/signals/*/*/*/US/*.jsonl')
    assert files
