"""Tests for speech configuration."""

from karen.core.config import KarenConfig, SpeechConfig


def test_speech_config_defaults():
    cfg = SpeechConfig()
    assert cfg.backend == "auto"
    assert cfg.model == "base"
    assert cfg.language == ""
    assert cfg.device == "auto"
    assert cfg.compute_type == "float16"


def test_karen_config_has_speech():
    cfg = KarenConfig()
    assert hasattr(cfg, "speech")
    assert isinstance(cfg.speech, SpeechConfig)
    assert cfg.speech.backend == "auto"


def test_karen_system_has_speech_backend():
    """KarenSystem has a speech_backend attribute."""
    from karen.system import KarenSystem

    assert "speech_backend" in KarenSystem.__dataclass_fields__
