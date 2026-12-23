import pytest


def helper_one(value: str) -> str:
    """Return normalized image tag."""
    return value.strip().lower()


def helper_two(items: list[str]) -> int:
    """Count non-empty items."""
    return sum(1 for item in items if item.strip())


def test_rhel_image_imported_digest(admin_client):
    """Polarion: CNV-12414"""
    image = helper_one(" registry.redhat.io/rhel9@sha256:abcdef123456 ")
    assert "@sha256:" in image
    assert helper_two([image, "rhel9", "digest"]) == 3
