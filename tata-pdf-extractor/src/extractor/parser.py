import re
from typing import Dict, Optional

def _clean_line(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()

def _find_first(patterns, text) -> Optional[str]:
    # Try multiple patterns until one hits
    for pat in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE | re.MULTILINE)
        if m:
            return _clean_line(m.group(1))
    return None

def _find_line_with_tokens(text: str, tokens) -> Optional[str]:
    # Return the first line that contains all tokens (case-insensitive)
    for raw in text.splitlines():
        line = _clean_line(raw)
        low = line.lower()
        if all(tok in low for tok in tokens):
            return line
    return None

def _extract_left_right_from_line(line: str):
    # Extract numeric tokens and guess Left/Right as first and third numbers (skipping qualifiers)
    nums = re.findall(r"-?\d+(?:\.\d+)?", line)
    if not nums:
        return None, None
    if len(nums) >= 4:
        # Usually: left_value, left_qual, right_value, right_qual
        try:
            left = float(nums[0])
            right = float(nums[2])
            return left, right
        except Exception:
            pass
    if len(nums) >= 2:
        try:
            # Fallback: last two numbers
            left = float(nums[-2])
            right = float(nums[-1])
            return left, right
        except Exception:
            pass
    # Could not parse
    return None, None

def parse_measurement_report(text: str) -> Dict[str, object]:
    \"""
    Parse the report text and return a dict with required fields.
    Missing fields are filled with None.
    \"""
    result = {
        "Part No": None,
        "Machine No": None,
        "FP Max Left": None,
        "FP Max Right": None,
        "FU Max Left": None,
        "FU Max Right": None,
        "FP Left": None,
        "FP Right": None,
        "Pitch Line Runout": None,
    }

    # ---- Header values ----
    part_no = _find_first([
        r"\\bPart\\s*No\\.?\\s*[:\\-]?\\s*([^\\n\\r]+)"
    ], text)
    result["Part No"] = part_no

    machine_no = _find_first([
        r"\\bMachine\\s*No\\.?\\s*[:\\-]?\\s*([^\\n\\r]+)",
        r"\\bCust\\./Mach\\.?\\s*No\\.?\\s*[:\\-]?\\s*([^\\n\\r]+)"
    ], text)
    result["Machine No"] = machine_no

    # ---- Table rows ----
    # FP Max
    line = _find_line_with_tokens(text, ("fp", "max"))
    if line:
        l, r = _extract_left_right_from_line(line)
        result["FP Max Left"] = l
        result["FP Max Right"] = r

    # FU Max
    line = _find_line_with_tokens(text, ("fu", "max"))
    if line:
        l, r = _extract_left_right_from_line(line)
        result["FU Max Left"] = l
        result["FU Max Right"] = r

    # FP Left/Right from "Total Index Error ... Fp" row
    line = (_find_line_with_tokens(text, ("total", "index", "error", "fp"))
            or _find_line_with_tokens(text, ("t", "s", "total", "index", "error", "fp"))
            or _find_line_with_tokens(text, ("index", "error", "fp")))
    if line:
        l, r = _extract_left_right_from_line(line)
        result["FP Left"] = l
        result["FP Right"] = r

    # Pitch Line Runout
    line = (_find_line_with_tokens(text, ("pitch", "line", "run", "out"))
            or _find_line_with_tokens(text, ("runout",)))
    if line:
        l, r = _extract_left_right_from_line(line)
        # If there is only one value for Runout, take the first as the overall
        result["Pitch Line Runout"] = l if l is not None else r

    return result
