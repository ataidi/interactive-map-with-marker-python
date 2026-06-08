import folium

m = folium.Map(
    location=[-4.4419, 15.2663],
    zoom_start=10
)

folium.Marker(
    [-4.4419, 15.2663],
    popup="Kinshasa"
).add_to(m)

m.save("kinshasa_map.html")

m