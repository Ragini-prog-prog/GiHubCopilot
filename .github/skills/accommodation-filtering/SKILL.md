---
name: Accommodation Filtering
description: Apply and test amenity and property-type filters consistently
---

# Accommodation Filtering

Use this capability for changes involving accommodation search results, amenity filters, property-type filters, filter combinations, or result counts.

## Rules

- Treat active amenity and property-type criteria as filters.
- Use AND semantics within an amenity set unless requirements explicitly state otherwise.
- Use OR semantics across property types unless requirements explicitly state otherwise.
- Combine amenity and property-type groups with AND semantics.
- Ignore filter values that are empty or not present in the supported option set.
- Use stable sorting and preserve the input order when sorting is not requested.
- Keep filtering independent of presentation concerns.
