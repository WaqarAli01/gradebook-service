# Lab 08 Notes



## `pct(` Callers and Hidden Dependency

| Caller | Hidden dependency | Change needed |
| --- | --- | --- |
| `gradebook.py:165` (`Handler._get` student detail) | `pct(sid)` reads module-level `gradebook.STATE` | Pass explicit state: `gradebook.pct(STATE, sid)` |
| `gradebook.py:179` (`Handler._get` `/report` route) | `pct(sid)` reads module-level `gradebook.STATE` | Pass explicit state: `gradebook.pct(STATE, sid)` |
| `tests/test_pct.py:7,12,17` | Calls `gradebook.pct("S1")` relying on patched/global `STATE` | Replace `loaded` fixture with plain `state` dict and call `gradebook.pct(state, "S1")` |
| `tests/test_properties.py:27` | Calls `gradebook.pct("S1")` relying on patched/global `STATE` | Pass local `state` dict directly to `gradebook.pct(state, "S1")` and remove `patch.object` for `pct()` |