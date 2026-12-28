from ..utils.filter_utils import filter_accommodations

_UNSET = object()


def search_accommodations(accommodations, criteria=_UNSET):
    if criteria is _UNSET:
        return filter_accommodations(accommodations)
    return filter_accommodations(accommodations, criteria)
