from copy import deepcopy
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

    def test_callback_clear_free_wifi_retains_hotel_and_original_order(self):
        accommodations = [
            {"id": "hotel-no-wifi-1", "propertyType": "Hotel", "amenities": ["Pool"]},
            {"id": "hotel-wifi-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "apartment-wifi", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
            {"id": "hotel-no-wifi-2", "propertyType": "Hotel", "amenities": []},
            {"id": "hotel-wifi-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
        ]
        original_snapshot = deepcopy(accommodations)
        results = []
        forwarded_criteria = []
        source_lists = []

        def search_with_criteria(criteria):
            forwarded_criteria.append(deepcopy(criteria))
            source_lists.append(accommodations)
            results.append(search_accommodations(accommodations, criteria))

        panel = FilterPanel(on_change=search_with_criteria)
        panel.handle_change(
            {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}
        )
        panel.handle_change({"amenities": [], "propertyTypes": ["Hotel"]})

        self.assertEqual(
            forwarded_criteria,
            [
                {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]},
                {"amenities": [], "propertyTypes": ["Hotel"]},
            ],
        )
        self.assertEqual(source_lists, [accommodations, accommodations])
        self.assertTrue(all(source is accommodations for source in source_lists))
        self.assertEqual(
            [[item["id"] for item in result] for result in results],
            [
                ["hotel-wifi-1", "hotel-wifi-2"],
                [
                    "hotel-no-wifi-1",
                    "hotel-wifi-1",
                    "hotel-no-wifi-2",
                    "hotel-wifi-2",
                ],
            ],
        )
        self.assertNotIn(
            "apartment-wifi", [item["id"] for item in results[1]]
        )
        self.assertEqual(accommodations, original_snapshot)


if __name__ == "__main__":
    unittest.main()
