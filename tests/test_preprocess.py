"""Tests for SDK preprocess module."""


class TestPreprocessing:
    """Tests for preprocessing functionality."""

    def test_features_structure(self, sample_features):
        """Test features have correct structure."""
        assert sample_features is not None
        assert "id" in sample_features
        assert "phash" in sample_features

    def test_phash_format(self, sample_features):
        """Test pHash has correct format."""
        phash = sample_features["phash"]
        assert isinstance(phash, str)
        assert len(phash) > 0

    def test_embedding_dimensions(self, sample_features):
        """Test CLIP embedding has correct dimensions."""
        embedding = sample_features["clip_embedding"]
        assert isinstance(embedding, list)
        assert len(embedding) == 512

    def test_file_size_valid(self, sample_features):
        """Test file size is positive."""
        assert sample_features["file_size"] > 0

    def test_format_is_string(self, sample_features):
        """Test format is a string."""
        assert isinstance(sample_features["format"], str)
