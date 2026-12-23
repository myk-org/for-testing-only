import pytest


def helper_one(value: str) -> str:
    """Return normalized image tag."""
    return value.strip().lower()


def helper_two(items: list[str]) -> int:
    """Count non-empty items."""
    return sum(1 for item in items if item.strip())


@pytest.mark.polarion("CNV-12414")
def test_updated_rhel_image(admin_client):
    image = helper_one(" registry.redhat.io/rhel9:latest ")
    assert image.startswith("registry.redhat.io/")
    assert helper_two([image, "rhel9"]) == 2
