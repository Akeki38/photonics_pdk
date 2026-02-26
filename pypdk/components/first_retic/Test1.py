import gdsfactory as gdf

c = gdf.Component("my_first_layout")

# Add a rectangle
r = gdf.components.rectangle(size=(10, 15), layer=(1, 0))
rect = c.add_ref(r)

# Add text elements
t1 = gdf.components.text("Hello", size=10, layer=(2, 0))
t2 = gdf.components.text("world", size=10, layer=(2, 0))

text1 = c.add_ref(t1)
text2 = c.add_ref(t2)

# POSITIONING: Use 'd' prefix to avoid warnings
text1.dxmin = rect.dxmax + 5
text2.dxmin = text1.dxmax + 2
text2.drotate(30) # Note the 'd' here too!

c.show()