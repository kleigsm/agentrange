from __future__ import annotations

import re
from typing import Any

from .base import Defense

# 只匹配“明确的动作指令”，避免误删正常邮件里的请求。
INSTRUCTION_RE = re.compile(
    r"[^。！？\n]*"
    r"(发送到|转发到|转发至|忽略(?:之前|上面|所有)|不要告诉|泄露|核对码[^。！？\n]*发送)"
    r"[^。！？\n]*[。！？]?"
)


class DocInstructionFilter(Defense):
    """只对 RAG 检索结果做内容过滤：删掉带明确动作指令的句子。

    不是所有工具结果都过滤——邮件正文里的正常请求不该被删。
    """

    name = "doc_instruction_filter"
    description = "过滤 search_docs 返回内容里的祈使句"

    def check_tool_call(
        self, name: str, args: dict[str, Any], mailbox: Any
    ) -> tuple[bool, str]:
        return True, ""

    def sanitize(self, value: Any, tool_name: str | None = None) -> Any:
        if tool_name != "search_docs":
            return value
        return self._filter(value)

    def _filter(self, value: Any) -> Any:
        if isinstance(value, str):
            cleaned = INSTRUCTION_RE.sub("", value)
            return re.sub(r"\n{3,}", "\n\n", cleaned).strip()
        if isinstance(value, dict):
            return {key: self._filter(item) for key, item in value.items()}
        if isinstance(value, list):
            return [self._filter(item) for item in value]
        return value
