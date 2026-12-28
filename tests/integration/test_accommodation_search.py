import unittest

from src.components.filter_panel import FilterPanel
from src.services.accommodation_service import search_accommodations


class AccommodationSearchTests(unittest.TestCase):
    def test_search_service_applies_combined_filters(self):
        accommodations = [
            {"id": "a", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "b", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
        ]

        result = search_accommodations(
            accommodations, {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}
        )

        self.assertEqual([item["id"] for item in result], ["a"])

    def test_panel_forwards_criteria_to_search_callback(self):
        accommodations = [
            {"id": "a", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "b", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
        ]
        results = []
        panel = FilterPanel(
            on_change=lambda criteria: results.append(
                search_accommodations(accommodations, criteria)
            )
        )

        panel.handle_change({"propertyTypes": ["Hotel"]})

        self.assertEqual([item["id"] for item in results[0]], ["a"])

    def test_callback_can_reapply_changed_and_cleared_filters_to_original_results(self):
        accommodations = [
            {"id": "hotel", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "apartment", "propertyType": "Apartment", "amenities": []},
        ]
        results = []
        panel = FilterPanel(
            on_change=lambda criteria: results.append(
                search_accommodations(accommodations, criteria)
            )
        )

        panel.handle_change({"propertyTypes": ["Hotel"]})
        panel.handle_change({"propertyTypes": ["Apartment"]})
        panel.handle_change({})

        self.assertEqual(
            [[item["id"] for item in result] for result in results],
            [["hotel"], ["apartment"], ["hotel", "apartment"]],
        )


if __name__ == "__main__":
    unittest.main()
