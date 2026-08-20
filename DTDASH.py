import folium
import math

# --- 1. Define Core Classes ---
class Drone:
    def __init__(self, drone_id, start, target, color):
        self.drone_id = drone_id
        self.start = start
        self.target = target
        self.color = color
        self.status = "Pre-Flight"
        self.path = []
        self.distance = self.calculate_distance(start, target)

    def calculate_distance(self, coord1, coord2):
        # Rough estimation of distance for dashboard purposes
        return math.sqrt((coord1[0] - coord2[0])**2 + (coord1[1] - coord2[1])**2) * 111.32 # Convert to approx km

    def simulate_path(self, obstacles):
        self.status = "In-Flight"
        # In a real system, you would call your A* or RRT* algorithm here.
        # For this script, we generate a mock path with a midpoint deviation to simulate obstacle avoidance.
        midpoint = [
            (self.start[0] + self.target[0]) / 2 + 0.003, # Artificial curve
            (self.start[1] + self.target[1]) / 2 + 0.003
        ]
        self.path = [self.start, midpoint, self.target]
        self.status = "Completed"

class Environment:
    def __init__(self, center_location):
        # Using CartoDB to prevent the 403 OpenStreetMap error!
        self.map = folium.Map(location=center_location, zoom_start=13, tiles='CartoDB positron')
        self.drones = []

    def add_obstacle(self, center, radius, name="Obstacle", color="orange"):
        folium.Circle(
            radius=radius, location=center, popup=name,
            color=color, fill=True, fill_opacity=0.3
        ).add_to(self.map)

    def add_drone(self, drone):
        self.drones.append(drone)
        # Add Launch Pad
        folium.Marker(
            drone.start, popup=f"{drone.drone_id} Launch Pad",
            icon=folium.Icon(color=drone.color, icon="arrow-up")
        ).add_to(self.map)
        # Add Target
        folium.Marker(
            drone.target, popup=f"{drone.drone_id} Target",
            icon=folium.Icon(color=drone.color, icon="flag")
        ).add_to(self.map)

    def run_mission(self):
        print("\n" + "="*40)
        print("🚀 DRONE FLEET DASHBOARD 🚀")
        print("="*40)
        print(f"{'ID':<10} | {'Status':<15} | {'Est. Dist (km)':<15}")
        print("-" * 40)

        for drone in self.drones:
            drone.simulate_path(obstacles=[]) # Pass environment data to path planner
            # Draw the path on the map
            folium.PolyLine(
                drone.path, weight=4, color=drone.color, 
                opacity=0.8, dash_array="10", tooltip=f"{drone.drone_id} Flight Path"
            ).add_to(self.map)
            
            # Print to Terminal Dashboard
            print(f"{drone.drone_id:<10} | {drone.status:<15} | {drone.distance:.2f} km")
        
        print("="*40 + "\n")
        self.map.save("fleet_mission_dashboard.html")
        print("✅ Mission planned! Open 'fleet_mission_dashboard.html' in your browser.")


# --- 2. Build and Execute the Mission ---

# Initialize Environment centered on Pune/Pimpri-Chinchwad area
pune_env = Environment(center_location=[18.60, 73.80])

# Add Environmental Constraints
pune_env.add_obstacle(center=[18.6340, 73.8070], radius=500, name="No-Fly Zone: Military", color="red")
pune_env.add_obstacle(center=[18.5900, 73.7800], radius=300, name="Obstacle: Tall Buildings", color="orange")

# Deploy Drones
drone_1 = Drone(drone_id="Alpha-1", start=[18.6279, 73.7997], target=[18.6500, 73.8200], color="blue")
drone_2 = Drone(drone_id="Bravo-2", start=[18.5800, 73.7500], target=[18.6100, 73.8100], color="green")
drone_3 = Drone(drone_id="Charlie-3", start=[18.6100, 73.7400], target=[18.5700, 73.8100], color="purple")

pune_env.add_drone(drone_1)
pune_env.add_drone(drone_2)
pune_env.add_drone(drone_3)

# Execute
pune_env.run_mission()