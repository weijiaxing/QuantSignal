from core.orchestrator.fuse import FusionEngine
from core.interfaces.base import CandidateSignal

def test_fusion_majority():
    fe = FusionEngine()
    cands = [CandidateSignal('QQQ','long','1m',80,{'a':1}),
             CandidateSignal('QQQ','short','1m',20,{'b':1})]
    sig = fe.fuse(cands, price=100)
    assert sig is not None and sig.entry == 100
