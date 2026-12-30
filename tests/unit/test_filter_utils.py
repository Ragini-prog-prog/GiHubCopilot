from copy import deepcopy
import unittest

from src.utils.filter_utils import filter_accommodations


class FilterAccommodationsTests(unittest.TestCase):
    def setUp(self):
        self.accommodations = [
            {"id": "hotel-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi", "Pool"]},
            {"id": "hotel-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "apartment-1", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
        ]

    def test_returns_all_accommodations_when_no_filters_are_active(self):
        self.assertEqual(filter_accommodations(self.accommodations), self.accommodations)

    def test_filters_by_hotel_property_type(self):
        result = filter_accommodations(self.accommodations, {"propertyTypes": ["Hotel"]})
        self.assertEqual([item["id"] for item in result], ["hotel-1", "hotel-2"])

    def test_filters_by_free_wifi_amenity(self):
        result = filter_accommodations(self.accommodations, {"amenities": ["Free Wi-Fi"]})
        self.assertEqual(
            [item["id"] for item in result], ["hotel-1", "hotel-2", "apartment-1"]
        )

    def test_combines_amenity_and_property_type_filters(self):
        result = filter_accommodations(
            self.accommodations,
            {"amenities": ["Free Wi-Fi", "Pool"], "propertyTypes": ["Hotel"]},
        )
        self.assertEqual([item["id"] for item in result], ["hotel-1"])

    def test_supports_case_insensitive_filter_matching(self):
        result = filter_accommodations(
            self.accommodations,
            {"amenities": ["free wi-fi"], "propertyTypes": ["hotel"]},
        )
        self.assertEqual(len(result), 2)

    def test_combined_filters_normalize_case_and_surrounding_whitespace(self):
        records = [
            {"id": "match", "propertyType": " HoTeL ", "amenities": [" FrEe Wi-Fi "]},
            {"id": "wrong-amenity", "propertyType": " hOtEl ", "amenities": [" PoOl "]},
            {
                "id": "wrong-type",
                "propertyType": " ApArTmEnT ",
                "amenities": [" fReE wI-fI "],
            },
        ]
        result = filter_accommodations(
            records, {"amenities": ["  fReE wI-fI  "], "propertyTypes": ["  hOtEl  "]}
        )
        self.assertEqual([item["id"] for item in result], ["match"])

    def test_property_types_use_or_and_preserve_order(self):
        result = filter_accommodations(
            self.accommodations, {"propertyTypes": ["Hotel"]}
        )
        self.assertEqual([item["id"] for item in result], ["hotel-1", "hotel-2"])
        self.assertEqual(
            filter_accommodations(
                self.accommodations, {"propertyTypes": ["Apartment", "Hotel"]}
            ),
            self.accommodations,
        )

    def test_matching_is_exact_not_substring(self):
        self.assertEqual(
            filter_accommodations(self.accommodations, {"propertyTypes": ["Hot"]}),
            [],
        )

    def test_invalid_result_set_and_null_criteria_match_existing_behavior(self):
        self.assertEqual(filter_accommodations(None), [])
        with self.assertRaises(TypeError):
            filter_accommodations(self.accommodations, None)

    def test_multiple_amenities_require_all_selected_values(self):
        result = filter_accommodations(
            self.accommodations, {"amenities": ["Free Wi-Fi", "Pool"]}
        )
        self.assertEqual([item["id"] for item in result], ["hotel-1"])

    def test_no_matches_and_empty_results(self):
        self.assertEqual(
            filter_accommodations(self.accommodations, {"amenities": ["Breakfast"]}),
            [],
        )
        self.assertEqual(filter_accommodations([], {"propertyTypes": ["Hotel"]}), [])

    def test_missing_fields_do_not_match_active_criteria(self):
        records = [
            {"id": "missing-amenities", "propertyType": "Hotel"},
            {"id": "missing-type", "amenities": ["Free Wi-Fi"]},
            {"id": "match", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
        ]
        result = filter_accommodations(
            records, {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]}
        )
        self.assertEqual([item["id"] for item in result], ["match"])

    def test_filtering_does_not_mutate_input(self):
        records = [{"id": "a", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]}]
        filter_accommodations(records, {"amenities": ["FREE WI-FI"]})
        self.assertEqual(
            records, [{"id": "a", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]}]
        )

    def test_clear_free_wifi_retains_hotel_and_original_order(self):
        accommodations = [
            {"id": "hotel-no-wifi-1", "propertyType": "Hotel", "amenities": ["Pool"]},
            {"id": "hotel-wifi-1", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
            {"id": "apartment-wifi", "propertyType": "Apartment", "amenities": ["Free Wi-Fi"]},
            {"id": "hotel-no-wifi-2", "propertyType": "Hotel", "amenities": []},
            {"id": "hotel-wifi-2", "propertyType": "Hotel", "amenities": ["Free Wi-Fi"]},
        ]
        original_snapshot = deepcopy(accommodations)

        initial_results = filter_accommodations(
            accommodations,
            {"amenities": ["Free Wi-Fi"], "propertyTypes": ["Hotel"]},
        )
        cleared_results = filter_accommodations(
            accommodations,
            {"amenities": [], "propertyTypes": ["Hotel"]},
        )

        self.assertEqual(
            [item["id"] for item in initial_results],
            ["hotel-wifi-1", "hotel-wifi-2"],
        )
        self.assertEqual(
            [item["id"] for item in cleared_results],
            [
                "hotel-no-wifi-1",
                "hotel-wifi-1",
                "hotel-no-wifi-2",
                "hotel-wifi-2",
            ],
        )
        self.assertNotIn("apartment-wifi", [item["id"] for item in cleared_results])
        self.assertEqual(accommodations, original_snapshot)


if __name__ == "__main__":
    unittest.main()
