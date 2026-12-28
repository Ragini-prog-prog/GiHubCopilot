from collections.abc import Mapping

_UNSET = object()


def _normalize(value):
    return value.strip().lower() if isinstance(value, str) else ""


def _normalize_list(values):
    if not isinstance(values, list):
        return []
    return [normalized for value in values if (normalized := _normalize(value))]


def filter_accommodations(accommodations, criteria=_UNSET):
    if not isinstance(accommodations, list):
        return []
    if criteria is None:
        raise TypeError("criteria must not be None")
    if not isinstance(criteria, Mapping):
        criteria = {}

    amenities = _normalize_list(criteria.get("amenities"))
    property_types = _normalize_list(criteria.get("propertyTypes"))
    results = []

    for accommodation in accommodations:
        record = accommodation if isinstance(accommodation, Mapping) else {}
        accommodation_amenities = _normalize_list(record.get("amenities"))
        accommodation_type = _normalize(record.get("propertyType"))

        if all(amenity in accommodation_amenities for amenity in amenities) and (
            not property_types or accommodation_type in property_types
        ):
            results.append(accommodation)

    return results
