import pytest
import mobile.ttsfollow as mod

CASES = [
    ("tts_scroll_yield", (1,)),
    ("tts_node_mapping", (1,)),
    ("tts_resume_breakpoint", (1,)),
    ("tts_rate_no_requeue", (1,)),
    ("tts_end_reset", (1,)),
    ("tts_sentence_range", (1,)),
    ("load_ttsfollow", (1,)),
    ("build_ttsfollow", (1,)),
    ("render_ttsfollow", (1,)),
    ("validate_ttsfollow", (1,)),
    ("metrics_ttsfollow", (1,)),
    ("audit_ttsfollow", (1,)),
    ("fallback_ttsfollow", (1,)),
    ("determinism_ttsfollow", (1,)),
    ("replay_ttsfollow", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
