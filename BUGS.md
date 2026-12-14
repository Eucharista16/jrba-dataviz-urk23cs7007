| # | Function | What goes wrong | Cause in the code | Fix | How I found it |
|---|---|---|---|---|---|
|1|hex_to_rgb|Leading # breaks conversion|Did not strip #|Strip prefix; validate lengths|Hex parser test|
|2|format_inr|Uses western grouping|Comma formatting groups by 3|Group last 3 then pairs|₹12,34,567 expected test|
|3|nice_ceiling|Already nice values round up|Strict comparison|Use <=|Boundary test 250|
|4|pct_share|Divides by max value|Used max instead of sum|Divide by total|[1,1,2] test|
|5|moving_average|Wrong trailing window|Slice excludes current and starts late|Use i-window+1:i+1|Five item window test|
|6|scale_colour|Wrong interpolation fraction|Divides by vmax instead of vmax-vmin|Normalize by range|Nonzero lower bound test|
