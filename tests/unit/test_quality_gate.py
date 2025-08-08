from core.quality.gate import QualityGate
from core.orchestrator.signal import Signal

def test_quality_reason():
    qg = QualityGate({'quality_gate': {'min_confidence': 50, 'min_rr': 1.2}})
    s = Signal('QQQ','long',100,99,102, 80,'1m',{})
    ok, reason = qg.evaluate(s)
    assert ok is True and reason == '通过'
