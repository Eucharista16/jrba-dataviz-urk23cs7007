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

# AI-assisted (ChatGPT/Codex), checked with task-specific expected values and the supplied data.
def test_hex_to_rgb_accepts_hash_and_short_form():
    assert viz_utils.hex_to_rgb("#E69F00") == (230, 159, 0)
    assert viz_utils.hex_to_rgb("E69F00") == (230, 159, 0)
    assert viz_utils.hex_to_rgb("#fff") == (255, 255, 255)

def test_format_inr_crores_and_negative():
    assert viz_utils.format_inr(124582860) == "₹12,45,82,860"
    assert viz_utils.format_inr(-1500) == "-₹1,500"

def test_nice_ceiling_keeps_boundary_value():
    assert viz_utils.nice_ceiling(87) == 100
    assert viz_utils.nice_ceiling(250) == 250
    assert viz_utils.nice_ceiling(1234567) == 2000000

def test_pct_share_divides_by_total():
    assert viz_utils.pct_share([1, 1, 2]) == [25.0, 25.0, 50.0]

def test_pct_share_zero_total_raises():
    with pytest.raises(ValueError):
        viz_utils.pct_share([0, 0])

def test_moving_average_includes_current_value():
    assert viz_utils.moving_average([1, 2, 3, 4, 5], 3) == [None, None, 2.0, 3.0, 4.0]

def test_scale_colour_full_range_and_clamping():
    assert viz_utils.scale_colour(50, 0, 100) == "#80B8D8"
    assert viz_utils.scale_colour(150, 100, 200) == "#80B8D8"

def test_luminance_and_contrast():
    assert redesign.relative_luminance("#FFFFFF") == 1.0
    assert redesign.relative_luminance("#0072B2") == 0.1525
    assert redesign.contrast_ratio("#000000", "#FFFFFF") == 21.0

def test_bill_statistics():
    stats = charts.bill_stats(charts.load_bills())
    assert stats == {"bills": 6000, "median": 165, "q1": 115, "q3": 240, "mean": 253.54, "pct_over_1000": 2.6}

def test_category_mix(sales):
    assert charts.category_mix(sales).loc["T Nagar", "Filter Coffee"] == 31.4

def test_dashboard_has_27_traces(sales):
    assert len(dashboard.build_dashboard(sales, charts.load_bills()).data) == 27

def test_dashboard_dropdown_masks_and_hover_templates(sales):
    fig = dashboard.build_dashboard(sales, charts.load_bills())
    buttons = fig.layout.updatemenus[0].buttons
    assert len(buttons) == 9
    for option_index, button in enumerate(buttons):
        visible = button.args[0]["visible"]
        assert len(visible) == 27
        assert sum(visible) == 3
        assert visible[option_index * 3: option_index * 3 + 3] == [True, True, True]
        assert sum(visible[:option_index * 3]) == 0
    assert all(trace.hovertemplate.endswith("<extra></extra>") for trace in fig.data)
    assert fig.data[0].customdata[0] == "₹1,05,89,700"
    assert fig.data[2].colorscale[0][1] == "#FFFFFF"

def test_dashboard_panel_data(sales):
    monthly, cats, heat = dashboard.panel_data(sales, charts.load_bills())
    assert int(monthly.sum()) == 124582860
    assert heat.shape == (7, 17)
    assert int(heat.to_numpy().sum()) == 6000

def test_story_chart_has_five_lines(sales):
    fig = story.story_chart(story.monthly_mix(sales))
    assert len(fig.axes[0].lines) == 5
    assert len(fig.axes) == 1
    assert len(fig.axes[0].texts) >= 5
    assert len(fig.axes[0].child_axes) == 0

def test_all_matplotlib_figures_have_labels_and_source(sales):
    monthly = charts.monthly_revenue(sales)
    outlets = charts.outlet_revenue(sales)
    mix = charts.category_mix(sales)
    bills = charts.load_bills()
    stats = charts.bill_stats(bills)
    df, r = charts.temp_vs_cold_coffee(sales, charts.load_weather())
    items = redesign.monthly_items(sales)
    figures = [charts.chart_q1(monthly), charts.chart_q2(outlets), charts.chart_q3(mix),
               charts.chart_q4(bills, stats), charts.chart_q5(df, r),
               redesign.fix_chart1(redesign.weekday_weekend(sales)),
               redesign.fix_chart2(items), redesign.fix_chart3(redesign.city_share(sales)),
               story.story_chart(story.monthly_mix(sales))]
    for fig in figures:
        assert len(fig.axes) == 1
        ax = fig.axes[0]
        assert ax.get_title() and ax.get_xlabel() and ax.get_ylabel()
        assert any("Source: Thenkoodu Kaapi sales data, 2025" in t.get_text() for t in fig.texts)

def test_weekday_weekend_values(sales):
    assert redesign.weekday_weekend(sales) == {"Weekday": 40446, "Weekend": 48236}

def test_lie_factor_nonzero_axis():
    assert redesign.lie_factor(100, 150, 80) == 5.0

def test_temperature_correlation(sales):
    assert charts.temp_vs_cold_coffee(sales, charts.load_weather())[1] == 0.91

def test_main_prints_expected_total(capsys):
    charts.main()
    assert "Total revenue: Rs 124582860" in capsys.readouterr().out

def test_write_html_uses_tmp_path(sales, tmp_path):
    fig = dashboard.build_dashboard(sales, charts.load_bills())
    path = dashboard.write_dashboard(fig, str(tmp_path / "index.html"))
    assert path.endswith("index.html")
    assert (tmp_path / "index.html").exists()
