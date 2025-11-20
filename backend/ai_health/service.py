from __future__ import annotations

import random
from typing import Dict, List

from listings.models import Listing


LABELS = [
    ("Excellent", "High confidence that equipment is in great condition."),
    ("Good", "Minor wear and tear detected, should be safe to rent."),
    ("Needs Repair", "Visible issues detected; recommend inspection or repair."),
]


def predict_equipment_health(listing: Listing) -> Dict[str, object]:
    """Placeholder predictor using simple heuristics over images.

    In production, replace this with a real ML model or external API.
    """

    images: List = list(listing.images.all())
    image_count = len(images)

    if image_count == 0:
        label, base_suggestion = LABELS[-1]
        confidence = 0.4
    elif image_count == 1:
        label, base_suggestion = LABELS[1]
        confidence = 0.65
    else:
        label, base_suggestion = LABELS[0]
        confidence = 0.9

    # Add a tiny bit of randomness so everything doesn't look identical
    confidence = max(0.3, min(0.98, confidence + random.uniform(-0.05, 0.05)))

    suggestions = [
        base_suggestion,
        "Capture clear photos from multiple angles (front, side, close-up).",
        "Highlight any existing scratches or issues for renter transparency.",
    ]

    return {
        "label": label,
        "confidence": round(confidence, 2),
        "suggestions": suggestions,
    }
