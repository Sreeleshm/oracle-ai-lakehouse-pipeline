import inspect
import json
import re

import plotly.express as px
import plotly.graph_objects as go

from ai.chat.intent import read_plan
from ai.models.chart_response import ChartResponse
from ai.models.visualization_response import VisualizationResponse
from utils.logger import logger


# Chart plans can select constructors and bind existing columns. All values
# passed to Plotly come from the query result, never from model-written code.
ROLES = set("x y z color size symbol names values parents ids dimensions lat lon locations "
            "theta r a b c x_start x_end open high low close source target value".split())
EXPRESS = {
    name: func for name, func in inspect.getmembers(px, inspect.isfunction)
    if not name.startswith("_") and "data_frame" in inspect.signature(func).parameters
}
SPECIAL = {"donut", "heatmap", "candlestick", "ohlc", "waterfall", "sankey", "indicator"}

ALIASES = {
    "doughnut": "donut", "box plot": "box", "bubble chart": "scatter",
    "radar chart": "line_polar", "heat map": "heatmap", "tree map": "treemap",
}


def named_chart(text):
    names = {name.replace("_", " "): name for name in set(EXPRESS) | SPECIAL}
    names.update(ALIASES)
    for label in sorted(names, key=len, reverse=True):
        if re.search(r"\b" + re.escape(label) + r"\s+(chart|plot|graph|diagram)\b", text, re.I):
            return names[label]
    for label in sorted(names, key=len, reverse=True):
        if re.search(r"\b" + re.escape(label) + r"\b", text, re.I):
            return names[label]
    return None


def requested_figure(question, request, frame, explicit):
    spec = read_plan(
        "Choose the chart the user explicitly asked for; if unsupported select unsupported. "
        "Return JSON with type, short title, and fields mapping Plotly argument names to "
        "exact column names. dimensions may be a list. For heatmap use x,y,z; for sankey "
        "source,target,value; for donut names,values; for indicator value. For stacked bars "
        "use bar with color and barmode stack. For horizontal bars use orientation h. "
        "Never generate code or data values.\n" + json.dumps({
            "question": question, "request": request, "required_type": explicit,
            "types": sorted(set(EXPRESS) | SPECIAL),
            "columns": {str(k): str(v) for k, v in frame.dtypes.items()},
        })
    )
    kind = explicit or spec["type"]
    fields = spec["fields"]
    if not isinstance(fields, dict) or not set(fields).issubset(ROLES):
        raise ValueError("Invalid chart field mapping")
    for role, column in fields.items():
        names = column if role == "dimensions" and isinstance(column, list) else [column]
        if not names or not all(isinstance(n, str) and n in frame.columns for n in names):
            raise ValueError("Chart refers to a missing result column")
    title = str(spec.get("title") or request)[:120]
    if kind in EXPRESS or kind == "donut":
        func = EXPRESS["pie" if kind == "donut" else kind]
        if not fields or not set(fields).issubset(inspect.signature(func).parameters):
            raise ValueError("Incompatible chart axes")
        options = dict(fields)
        if kind == "donut":
            options["hole"] = .48
        if kind == "bar" and spec.get("barmode") in ("stack", "group", "relative"):
            options["barmode"] = spec["barmode"]
        if "orientation" in inspect.signature(func).parameters and spec.get("orientation") in ("h","v"):
            options["orientation"] = spec["orientation"]
        fig = func(frame, **options)
    elif kind == "heatmap":
        matrix = frame.pivot(index=fields["y"], columns=fields["x"], values=fields["z"])
        fig = go.Figure(go.Heatmap(x=matrix.columns, y=matrix.index, z=matrix.values))
    elif kind == "sankey":
        sources = frame[fields["source"]].astype(str)
        targets = frame[fields["target"]].astype(str)
        labels = list(dict.fromkeys([*sources, *targets]))
        indices = {label: i for i, label in enumerate(labels)}
        fig = go.Figure(go.Sankey(node=dict(label=labels), link=dict(
            source=sources.map(indices), target=targets.map(indices), value=frame[fields["value"]])))
    elif kind == "indicator" and len(frame) == 1:
        fig = go.Figure(go.Indicator(mode="number", value=float(frame[fields["value"]].iloc[0])))
    elif kind in ("waterfall", "ohlc", "candlestick"):
        constructor = {"waterfall": go.Waterfall, "ohlc": go.Ohlc, "candlestick": go.Candlestick}[kind]
        roles = ("x","y") if kind == "waterfall" else ("x","open","high","low","close")
        fig = go.Figure(constructor(**{r: frame[fields[r]] for r in roles}))
    else:
        raise ValueError("Unsupported chart or incompatible data")
    return kind, title, fig


def chart_for_result(question, request, frame, original_question):
    choice = VisualizationResponse(show_chart=False)
    if request == "none" or frame.empty:
        return choice, ChartResponse(generated=False)
    try:
        explicit = named_chart(original_question) if (request != "auto" or
            re.search(r"\b(chart|plot|graph|diagram)\b", original_question, re.I)) else None
        if request == "auto" and explicit is None:
            numbers = list(frame.select_dtypes(include="number").columns)
            labels = [col for col in frame if col not in numbers]
            kind = "bar"
            if numbers:
                metric = numbers[0]
                if not labels and len(numbers) > 1:
                    metric = numbers[1]
                    labels = [numbers[0]]
                title = metric.replace("_", " ").title()
                x = frame[labels[0]].astype(str) if labels else (
                    [title] if len(frame) == 1 else list(range(1, len(frame)+1)))
                fig = go.Figure(go.Bar(x=x, y=frame[metric]))
            else:
                label = frame.columns[0]
                counts = frame[label].value_counts().head(20)
                title = "Frequency by " + label.replace("_", " ").title()
                fig = go.Figure(go.Bar(x=counts.index.astype(str), y=counts.values))
        else:
            kind, title, fig = requested_figure(question, request, frame, explicit or named_chart(request))
        fig.update_layout(title=title, template="plotly_white")
        choice = VisualizationResponse(show_chart=True, chart_type=kind)
        return choice, ChartResponse(
            generated=True, chart_type=kind, chart_title=title, figure=json.loads(fig.to_json()),
            chart_html=fig.to_html(full_html=True, include_plotlyjs="cdn"),
        )
    except Exception:
        logger.exception("Chart request could not be rendered")
        return choice, ChartResponse(generated=False, error="That chart could not be drawn from these result columns.")
