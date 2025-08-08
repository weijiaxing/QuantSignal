from core.config.loader import ConfigLoader
from core.config.resolver import ParameterResolver

def test_resolver_layers():
    loader = ConfigLoader()
    inds = loader.load_yaml("indicators.yaml")
    mkts = loader.load_yaml("markets.yaml")
    r = ParameterResolver(inds, mkts)
    qqq = r.resolve("equities_intraday","us","QQQ")
    aapl = r.resolve("equities_intraday","us","AAPL")
    assert qqq["orb_minutes"] == 10
    assert aapl["orb_minutes"] == 20
    assert qqq["vwap_band_pct"] < aapl["vwap_band_pct"]
