from __future__ import annotations

import pytest


@pytest.fixture
def ollama_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOCAL_MODEL", "llama3")
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")


@pytest.mark.usefixtures("ollama_env")
def test_get_llm_compativel_com_agent_crewai() -> None:
    from crewai import Agent

    from config.settings import get_llm

    llm = get_llm()
    agent = Agent(role="t", goal="g", backstory="b", llm=llm)
    assert agent.llm is not None
