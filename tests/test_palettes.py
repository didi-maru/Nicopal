import pytest

import nicopal as npl


@pytest.fixture(params=npl.pal_list())
def palette(request):
    return request.param


def test_palettes(palette):
    assert len(npl.pal_hex(palette)) > 0, f"Palette {palette} is empty"
