import folium
import numpy as np

# 1. Define Coordinates (Using Pimpri-Chinchwad / Pune area)
start_coord = [18.6279, 73.7997]  # Drone Launch Pad
target_coord = [18.6400, 73.8150] # Target Destination

# Define a simulated obstacle (e.g., a tall building or restricted airspace)
obstacle_center = [18.6340, 73.8070]
obstacle_radius = 400 # meters

# 2. Initialize the Real-World Map
# We use standard OpenStreetMap tiles
drone_map = folium.Map(location=start_coord, zoom_start=14, tiles='CartoDB positron')
# 3. Add UI Elements to the Map
# Start Marker
folium.Marker(
    start_coord, popup="Launch Pad", 
    icon=folium.Icon(color="green", icon="play")
).add_to(drone_map)

# Target Marker
folium.Marker(
    target_coord, popup="Target", 
    icon=folium.Icon(color="red", icon="flag")
).add_to(drone_map)

# Obstacle (No-Fly Zone)
folium.Circle(
    radius=obstacle_radius,
    location=obstacle_center,
    popup="Obstacle / No-Fly Zone",
    color="crimson",
    fill=True,
).add_to(drone_map)

# 4. Simulate Path Planning (Bypassing the Obstacle)
# In a full system, you would run A* here. For this script, we simulate 
# the resulting waypoints that route *around* the circular obstacle.
waypoints = [
    start_coord,
    [18.6320, 73.8010], # Approach
    [18.6360, 73.8015], # Skirt left of the obstacle
    [18.6380, 73.8080], # Clear the obstacle
    target_coord
]

# 5. Draw the Flight Path
folium.PolyLine(
    waypoints,
    weight=5,
    color="blue",
    opacity=0.8,
    dash_array="10",
    tooltip="Simulated Flight Path"
).add_to(drone_map)

# 6. Save to an interactive HTML file
drone_map.save("drone_mission_map.html")
print("Mission map generated! Open 'drone_mission_map.html' in your web browser.")