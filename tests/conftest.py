import pytest
from stario.testing import TestClient

from app.main import bootstrap


@pytest.fixture
async def client():
    async with TestClient(bootstrap, request_timeout=5) as c:
        yield c
