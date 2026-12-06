def running(cfg):
    """config.toml with every stopped strategy running again ([main],
    [early], [launch], [main_1min], [robinhood], [convergence], momentum variants,
    main (1 min) versions and viral versions with stopped = true), so the
    tests of their buying rules still test them. The stopping itself is
    tested with the real config."""
    import copy
    cfg = copy.deepcopy(cfg)
    for name in ("main", "early", "launch", "main_1min", "robinhood", "convergence"):
        cfg.get(name, {}).pop("stopped", None)
    for v in cfg.get("momentum", {}).get("variants", []):
        v.pop("stopped", None)
    for v in cfg.get("main_1min", {}).get("versions", []):
        v.pop("stopped", None)
    for v in cfg.get("viral", {}).get("versions", []):
        v.pop("stopped", None)
    return cfg
