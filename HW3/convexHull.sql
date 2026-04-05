SELECT ST_AsText(ST_ConvexHull(ST_Collect(geom)))
FROM usc_locations;