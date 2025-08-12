from main import sort


def test_standard_package():
    # Normal package, well below thresholds
    assert sort(50, 50, 50, 10) == "STANDARD"
    # Package just below all thresholds
    assert sort(99, 99, 99, 19.9) == "STANDARD"


def test_bulky_by_volume():
    # Exactly at volume threshold (1,000,000 cm³)
    assert sort(100, 100, 100, 10) == "SPECIAL"
    # Above volume threshold
    assert sort(101, 100, 100, 10) == "SPECIAL"


def test_bulky_by_dimension():
    # Exactly at dimension threshold (150 cm)
    assert sort(150, 50, 50, 10) == "SPECIAL"
    assert sort(50, 150, 50, 10) == "SPECIAL"
    assert sort(50, 50, 150, 10) == "SPECIAL"
    # Above dimension threshold
    assert sort(151, 50, 50, 10) == "SPECIAL"


def test_heavy_package():
    # Exactly at mass threshold (20 kg)
    assert sort(50, 50, 50, 20) == "SPECIAL"
    # Above mass threshold
    assert sort(50, 50, 50, 20.1) == "SPECIAL"


def test_rejected_package():
    # Bulky by volume and heavy
    assert sort(100, 100, 100, 20) == "REJECTED"
    # Bulky by dimension and heavy
    assert sort(150, 50, 50, 20) == "REJECTED"
    # Bulky by both volume and dimension and heavy
    assert sort(150, 100, 100, 20) == "REJECTED"


def test_edge_cases():
    # Zero dimensions and mass
    assert sort(0, 0, 0, 0) == "STANDARD"
    # Very small dimensions with heavy mass
    assert sort(1, 1, 1, 20) == "SPECIAL"
    # Large dimensions just below volume threshold
    assert sort(99, 99, 101, 10) == "STANDARD"


def test_negative_values():
    # See: README.md, at the Notes section
    # Negative dimensions
    assert (
        sort(-50, 50, 50, 10) == "STANDARD"
    )  # Treated as standard due to negative volume be less than treshold
    # Negative mass
    assert sort(50, 50, 50, -10) == "STANDARD"


def test_floating_point_values():
    # Floating point dimensions
    assert sort(99.9, 99.9, 99.9, 19.9) == "STANDARD"
    # Floating point just over thresholds
    assert sort(100.1, 100.1, 100.1, 20.1) == "REJECTED"
