## CommonRoad Global Planner
![Logo](assets/global_planner_logo.png)Global Planning can greatly benefit motion planning for autonomous driving by guiding them with global information.
The CommonRoad Global Planner comprises the CommonRoad Route Planner ([documentation](https://cps.pages.gitlab.lrz.de/commonroad-route-planner/)) for
generating routes and smooth reference paths as well as the
CommonRoad Velocity Planner ([documentation](https://gitlab.lrz.de/cps/commonroad/commonroad-velocity-planner)), which implements several algorithms for planning velocity profiles.


## Installation
```bash
pip install commonroad-global-planner
```

## Paper
T. Mascetta, K. Northoff and M. Althoff: CommonRoad Global Planner: A Toolbox for Global Motion Planning
on Roads. Intelligent Vehicles Symposium (IV), 2025.


## Examples
The CommonRoad Global Planner provides an algorithm each for routing, reference path generation and three algorithms for 
velocity profile generation. If desired, the velocity profile planning algorithms also consider traffic lights and 
stop lines, if provided in the map. 

### Default Planner
![QP-Example](assets/qp_example.png)

### Fast Planner
![BB-Planner](assets/bb_example.png)

## Traffic Lights
![Traffic_lights](assets/example_light.png)

