from __future__ import annotations

from collections import OrderedDict

from engine.loaders.instance_loader import GuidebookInstance


def page_options(instance: GuidebookInstance) -> OrderedDict[str, str]:
    options: OrderedDict[str, str] = OrderedDict()
    options["overview"] = "Bắt đầu"

    for item in instance.navigation["items"]:
        if item["page_type"] != "stage_overview":
            continue
        options[item["id"]] = item["label"]
        for child_id in item.get("children", []):
            step = instance.steps[child_id]
            options[child_id] = f"  {step['title']}"

    return options


def page_kind(instance: GuidebookInstance, page_id: str) -> str:
    if page_id == "overview":
        return "overview"
    if page_id in instance.stages:
        return "stage"
    if page_id in instance.steps:
        return "step"
    raise KeyError(f"Unknown page id: {page_id}")
