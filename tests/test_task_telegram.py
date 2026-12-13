from json import loads
from types import SimpleNamespace
from unittest.mock import MagicMock

from app.serializers.telegram import Telegram
from app.tasks import task_telegram as module


def test_task_telegram_sends_the_task_to_the_chat(monkeypatch):
    post = MagicMock()
    monkeypatch.setattr(module, "post", post)
    monkeypatch.setenv("TOKEN", "test-token")

    module.task_telegram(
        initial_context=Telegram(chat_id=42, task={"id": 1}),
        task=SimpleNamespace(task_id=0, workflow_id=None),
    )

    sent = post.call_args.kwargs
    assert sent["url"] == "https://api.telegram.org/bottest-token/sendMessage"
    assert loads(sent["data"]) == {
        "chat_id": 42,
        "text": "```json\n{'id': 1}```",
        "parse_mode": "markdown",
    }
    post.return_value.raise_for_status.assert_called_once_with()
