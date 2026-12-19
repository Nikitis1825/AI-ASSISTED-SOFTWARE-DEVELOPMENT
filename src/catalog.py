"""Validation for the project's small, human-maintained control catalog."""


def validate_controls(controls):
    if not isinstance(controls, list):
        raise ValueError("controls must be a list")
    seen = set()
    for index, control in enumerate(controls):
        if not isinstance(control, dict):
            raise ValueError(f"controls[{index}] must be an object")
        for field in ("control_id", "title", "description"):
            if not isinstance(control.get(field), str) or not control[field].strip():
                raise ValueError(f"controls[{index}].{field} is required")
        if control["control_id"] in seen:
            raise ValueError(f"duplicate control_id: {control['control_id']}")
        seen.add(control["control_id"])
    return {c["control_id"] for c in controls}
