from abc import ABC, abstractmethod


class StorageBackend(ABC):
    @abstractmethod
    async def upload(self, path: str, data: bytes, content_type: str = "") -> str:
        ...

    @abstractmethod
    async def download(self, path: str) -> bytes:
        ...

    @abstractmethod
    async def sign_url(self, path: str, expires_in: int = 3600) -> str:
        ...

    @abstractmethod
    async def delete(self, path: str) -> None:
        ...
