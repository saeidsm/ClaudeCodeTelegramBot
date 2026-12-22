import json
from types import SimpleNamespace
from engines import claude_gateway as g
from engines.claude_adapter import ClaudeAdapter
import pytest

def test_aban_aliases(monkeypatch,tmp_path):
    env=tmp_path/'models.env'
    env.write_text('ANTHROPIC_MODEL=claude-sonnet-5-5\nANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-5\nANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5\nANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-4-5\nANTHROPIC_DEFAULT_FABLE_MODEL=claude-fable-5.2\n')
    monkeypatch.setattr(g,'settings',lambda: {'provider':'aban','executable':'/root/.local/bin/claude-aban-bot','env_file':str(env)})
    assert g.launch('fable')[1]=='claude-fable-5.2'
    assert ClaudeAdapter().default_model()=='claude-sonnet-5-5'
    with pytest.raises(ValueError):g.launch('gpt-6.1-terra')
    assert 'Aban AI' in g.failure_message('401 secret')
    assert 'secret' not in g.failure_message('401 secret')

@pytest.mark.parametrize('previous',['','chatgpt-local','openrouter','anthropic'])
def test_aban_blocks_cross_provider_resume(previous):
    with pytest.raises(ValueError):
        g.bind_provider(SimpleNamespace(claude_created=True,claude_provider=previous),{'provider':'aban'})
