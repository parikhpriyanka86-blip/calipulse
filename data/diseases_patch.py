# diseases_patch.py
# ─────────────────────────────────────────────────────────────────────────────
#  INSTRUCTION: Add this one line to the VERY END of data/diseases.py:
#
#       from data.diseases_patch import _apply_patch; _apply_patch(DISEASES)
#
#  That's all. This file does the rest automatically.
# ─────────────────────────────────────────────────────────────────────────────

from data.diseases_additions import (
    MEASLES_CLINICAL_GUIDANCE,
    TB_CLINICAL_GUIDANCE,
    HANTAVIRUS_DISEASE,
    EBOLA_DISEASE,
)


def _apply_patch(diseases_list):
    """
    Called once at the end of diseases.py.
    1. Injects clinical_guidance into Measles and TB entries
    2. Appends Hantavirus and Ebola if not already present
    3. Rebuilds CATEGORIES (handled by diseases.py's own line at bottom)
    """
    existing_ids = {d["id"] for d in diseases_list}

    for d in diseases_list:
        if d["id"] == "measles":
            d["clinical_guidance"] = MEASLES_CLINICAL_GUIDANCE
        elif d["id"] == "tuberculosis":
            d["clinical_guidance"] = TB_CLINICAL_GUIDANCE

    if "hantavirus" not in existing_ids:
        diseases_list.append(HANTAVIRUS_DISEASE)

    if "ebola" not in existing_ids:
        diseases_list.append(EBOLA_DISEASE)