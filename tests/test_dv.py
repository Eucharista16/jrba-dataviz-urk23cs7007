import matplotlib
matplotlib.use("Agg")
import pandas as pd
import pytest
import charts
import dashboard
import redesign
import story
import viz_utils
@pytest.fixture(scope="module")
def sales():
    return charts.load_sales()
def test_total_revenue(sales):
    assert int(sales["revenue"].sum()) == 124582860
def test_format_inr_indian_grouping():
    assert viz_utils.format_inr(1234567) == "₹12,34,567"
def test_lie_factor_axis_from_zero_is_one():
    assert redesign.lie_factor(100, 150, 0) == 1.0
def test_dashboard_has_one_option_per_outlet(sales):
    outlets = sorted(sales["outlet"].unique())
    assert dashboard.outlet_options(sales) == ["All outlets"] + outlets
# ---- my own tests below ----

def test_hex_to_rgb_accepts_hash_and_short_form():
    assert viz_utils.hex_to_rgb("#E69F00") == (230, 159, 0)
    assert viz_utils.hex_to_rgb("#fff") == (255, 255, 255)

def test_format_inr_uses_indian_grouping():
    assert viz_utils.format_inr(124582860) == "₹12,45,82,860"

def test_nice_ceiling_keeps_boundary_value():
    assert viz_utils.nice_ceiling(250) == 250

def test_pct_share_divides_by_total():
    assert viz_utils.pct_share([1, 1, 2]) == [25.0, 25.0, 50.0]

def test_moving_average_includes_current_value():
    assert viz_utils.moving_average([1, 2, 3, 4, 5], 3) == [None, None, 2.0, 3.0, 4.0]

def test_scale_colour_uses_full_range():
    assert viz_utils.scale_colour(150, 100, 200) == "#80B8D8"
