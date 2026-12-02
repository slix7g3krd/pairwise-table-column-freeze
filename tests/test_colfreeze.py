import pytest
import web.colfreeze as mod

CASES = [
    ("clf_sync_scroll", (1,)),
    ("clf_column_model", (1,)),
    ("clf_min_clamp", (1,)),
    ("clf_shadow_visible", (1,)),
    ("clf_width_persist", (1,)),
    ("clf_filter_keep", (1,)),
    ("load_colfreeze", (1,)),
    ("build_colfreeze", (1,)),
    ("render_colfreeze", (1,)),
    ("validate_colfreeze", (1,)),
    ("metrics_colfreeze", (1,)),
    ("audit_colfreeze", (1,)),
    ("fallback_colfreeze", (1,)),
    ("determinism_colfreeze", (1,)),
    ("replay_colfreeze", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
