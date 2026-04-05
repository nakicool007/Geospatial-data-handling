import math

# Homework parameters
R = 36
r = 9
a = 30

# Center around Tommy Trojan Fountain
center_lat = 34.0203
center_lon = -118.2853

coords = []

# Generate enough points for a closed 4-loop curve
t = 0.0
while t <= 8 * math.pi:
    x = (R + r) * math.cos((r / R) * t) - a * math.cos((1 + r / R) * t)
    y = (R + r) * math.sin((r / R) * t) - a * math.sin((1 + r / R) * t)

    # Scale so it fits USC campus
    lon = center_lon + (y / 10000.0)
    lat = center_lat + (x / 10000.0)

    coords.append((lon, lat))
    t += 0.01

# Write KML file
with open("spiro.kml", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
    f.write('<kml xmlns="http://www.opengis.net/kml/2.2">\n')
    f.write('<Document>\n')
    f.write('<Placemark>\n')
    f.write('<name>Spirograph</name>\n')
    f.write('<Style>\n')
    f.write('<LineStyle><color>ffff0000</color><width>3</width></LineStyle>\n')
    f.write('</Style>\n')
    f.write('<LineString>\n')
    f.write('<coordinates>\n')
    for lon, lat in coords:
        f.write(f"{lon},{lat} ")
    f.write('\n</coordinates>\n')
    f.write('</LineString>\n')
    f.write('</Placemark>\n')
    f.write('</Document>\n')
    f.write('</kml>\n')

print("spiro.kml created successfully!")