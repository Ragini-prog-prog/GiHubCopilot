_UNSET = object()


class FilterPanel:
    def __init__(self, on_change=_UNSET):
        self.on_change = (lambda criteria: None) if on_change is _UNSET else on_change

    def handle_change(self, criteria):
        self.on_change(criteria)
