"""Test configuration and fixtures."""
import pytest


@pytest.fixture
def sample_asset():
    """Sample asset data for testing."""
    return {"id": "test-asset-123", "source_url": "https://example.com/image.jpg", "license": "cc0", "source": "test"}


@pytest.fixture
def sample_features():
    """Sample features for testing."""
    return {
        "id": "test-asset-123",
        "phash": "a1b2c3d4e5f6g7h8",
        "clip_embedding": [0.1] * 512,
        "file_size": 245123,
        "format": "jpg",
    }
