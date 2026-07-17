from typing import TYPE_CHECKING, List, Generator

if TYPE_CHECKING:
    from langchain_core.language_models import BaseChatModel
    from .message import Chunk, Message
    from .tool import Tool

class JaeminiModel:
    def __init__(
        self,
        lc_model: BaseChatModel,
    ):
        self._lc_model = lc_model

    def call(
        self,
        messages: List["Message"],
        tools: List["Tool"] = [],
    ) -> "Message":
        return Message()

    def call_stream(self, messages: List["Message"]) -> Generator["Chunk", None, None]:
        yield Chunk()
