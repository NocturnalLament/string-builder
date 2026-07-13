from typing import List, Optional
class StringBuilder:
    def __init__(self, initial_str: str = "", chunks: Optional[List[str]] = None) -> None:
        # Initializes the stringbuilder class.
        self._chunks: List[str] = []
        if chunks is not None:
            self._chunks = chunks[:]

        if initial_str != "":
            self._chunks.append(initial_str)
    
    def append(self, chunk) -> "StringBuilder":
        self._chunks.append(chunk)
        return self

    def __str__(self) -> str:
        return "".join(self._chunks)
    
    def __truediv__(self, arg)  -> "StringBuilder":
        self._chunks.append(arg)
        return self
    
    def __rtruediv__(self, other) -> "StringBuilder":
        self._chunks.insert(0, other)
        return self
    
    def render(self, spacer=""):
        return spacer.join(self._chunks)