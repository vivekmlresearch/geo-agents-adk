Places Insights direct SQL must use SELECT WITH AGGREGATION_THRESHOLD, otherwise the query fails.

Tables are per country, for example places_insights___gb.places or places_insights___us.places.

Filter by place type with 'restaurant' IN UNNEST(types). Filter open businesses with business_status = 'OPERATIONAL'.

For density grids, group by an H3 index of the point column. Cells below the aggregation threshold are not returned, so a missing cell does not mean zero places.
