import time
from pathlib import Path
import os

# commonroad
from commonroad.common.file_reader import CommonRoadFileReader
from commonroad_velocity_planner.global_trajectory import GlobalTrajectory
from commonroad_velocity_planner.velocity_planner_interface import ImplementedPlanners

# own code base
from commonroad_global_planner.global_planner import GlobalPlanner
from commonroad_global_planner.utils.visualization import visualize_global_trajectory

class asdf:
    def __init__(self, planning_problem):
        self.planning_problem = planning_problem

def main(
    path_to_xml: str,
    output_dir_path: str,
    test: bool = False,
    save_img: bool = False,
) -> None:

    # cr-io
    scenario, planning_problem_set = CommonRoadFileReader(path_to_xml).open()
    planning_problem = list(planning_problem_set.planning_problem_dict.values())[0]

    global_planner: GlobalPlanner = GlobalPlanner(
        scenario=scenario,
        planning_problem=planning_problem
    )

    t_0 = time.perf_counter()
    global_trajectory: GlobalTrajectory = global_planner.plan_global_trajectory(
        use_regulatory_stop_elements=True,
        velocity_planner=ImplementedPlanners.QPPlanner,
        regulatory_elements_time_step=500
    )
    print(f"global planning took {time.perf_counter() -t_0}")

    if not test:
        save_img = save_img
        output_path = (
            Path(output_dir_path)
            / path_to_xml.split("/")[-1].split(".")[0]
        )
        output_path.mkdir(parents=True, exist_ok=True)
        visualize_global_trajectory(
            scenario=scenario,
            planning_problem=planning_problem,
            global_trajectory=global_trajectory,
            save_img=save_img,
            save_path=str(output_path / "global_traj.png"),
            test=test,
        )


if __name__ == "__main__":
    scenarios = "/home/tmasc/projects/cr-global-planner/commonroad-global-planner/scenarios"
    output_dir_path: str = "/home/tmasc/projects/cr-global-planner/commonroad-global-planner/output"
    for xml in sorted(os.listdir(scenarios)):
        if "light_test" not in xml:
            continue
        _xml = scenarios + "/" + xml
        main(path_to_xml=_xml, save_img=True, test=False, output_dir_path=output_dir_path)
