
class SelfHealing:
    def __init__(self, simulator):
        self.simulator = simulator
        self.recovery_logs = []

    def detect_congestion(self):
        cells = self.simulator.get_cells()
        congested_cells = []

        for name, cell in cells.items():
            utilization = (
                cell["users"] / cell["capacity"]
            ) * 100

            if utilization >= 100:
                congested_cells.append(name)

        return congested_cells

    def recover_network(self):
        cells = self.simulator.get_cells()
        congested_cells = self.detect_congestion()

        self.recovery_logs = []

        if not congested_cells:
            self.recovery_logs.append(
                "No congestion detected. Network is stable."
            )
            return self.recovery_logs

        for source_name in congested_cells:
            source = cells[source_name]

            excess_users = (
                source["users"] - source["capacity"]
            )

            if excess_users <= 0:
                continue

            self.recovery_logs.append(
                f"Congestion detected in {source_name}."
            )

            for target_name, target in cells.items():

                if target_name == source_name:
                    continue

                available_capacity = (
                    target["capacity"] - target["users"]
                )

                if available_capacity <= 0:
                    continue

                users_to_move = min(
                    excess_users,
                    available_capacity
                )

                source["users"] -= users_to_move
                target["users"] += users_to_move
                excess_users -= users_to_move

                self.recovery_logs.append(
                    f"{users_to_move} users shifted from "
                    f"{source_name} to {target_name}."
                )

                if excess_users == 0:
                    break

            if excess_users > 0:
                self.recovery_logs.append(
                    f"Warning: {excess_users} users could "
                    f"not be redistributed."
                )

        self.recovery_logs.append(
            "Recovery process completed."
        )

        return self.recovery_logs
