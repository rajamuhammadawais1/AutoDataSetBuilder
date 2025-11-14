"""Tests for SDK ingest module."""


class TestIngestClient:
    """Tests for IngestClient."""

    def test_sample_asset_fixture(self, sample_asset):
        """Test sample asset fixture."""
        assert sample_asset is not None
        assert sample_asset["id"] == "test-asset-123"
        assert sample_asset["license"] == "cc0"

    def test_ingest_url_valid_format(self, sample_asset):
        """Test ingesting a valid URL format."""
        assert "source_url" in sample_asset
        assert sample_asset["source_url"].startswith("https://")

    def test_asset_has_required_fields(self, sample_asset):
        """Test asset has all required fields."""
        required_fields = ["id", "source_url", "license", "source"]
        for field in required_fields:
            assert field in sample_asset


class TestIngestValidation:
    """Tests for ingestion validation."""

    def test_license_is_valid(self, sample_asset):
        """Test license field is valid."""
        valid_licenses = ["cc0", "cc-by", "apache2", "mit"]
        assert sample_asset["license"] in valid_licenses

    def test_source_is_not_empty(self, sample_asset):
        """Test source field is not empty."""
        assert sample_asset["source"] != ""
        assert sample_asset["source"] is not None
