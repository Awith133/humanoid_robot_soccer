def test_imports():
    import hsoccer
    from hsoccer.agents import baseline
    from hsoccer.sim import server_api
    assert hasattr(baseline, "policy")
    assert hasattr(server_api, "SoccerServerClient")
