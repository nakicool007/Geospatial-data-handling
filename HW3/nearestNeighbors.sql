SELECT b.name, ST_X(b.geom) AS lon, ST_Y(b.geom) AS lat
FROM usc_locations a
JOIN usc_locations b
  ON a.name = 'Home'
 AND b.name <> 'Home'
ORDER BY a.geom <-> b.geom
LIMIT 4;