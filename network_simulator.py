
import pandas as pd


class NetworkSimulator:
    def __init__(self):
        self.cells = {
            "Cell A": {
                "capacity": 100,
                "users": 120,
                "base_throughput": 100
            },
            "Cell B": {
                "capacity": 100,
                "users": 30,
                "base_throughput": 100
            },
            "Cell C": {
                "capacity": 100,
                "users": 20,
                "base_throughput": 100
            }
        }

    def get_network_status(self):
        results = []

        for name, cell in self.cells.items():
            capacity = cell["capacity"]
            users = cell["users"]

            utilization = (users / capacity) * 100

            if utilization >= 100:
                status = "Congested"
            elif utilization >= 80:
                status = "Warning"
            else:
                status = "Healthy"

            throughput = (
                cell["base_throughput"]
                * min(1, capacity / max(users, 1))
            )

            results.append({
                "Cell": name,
                "Users": users,
                "Capacity": capacity,
                "Utilization (%)": round(utilization, 2),
                "Throughput (Mbps)": round(throughput, 2),
                "Status": status
            })

        return pd.DataFrame(results)

    def update_users(self, cell_name, users):
        if cell_name in self.cells:
            self.cells[cell_name]["users"] = max(0, int(users))

    def get_cells(self):
        return self.cells
