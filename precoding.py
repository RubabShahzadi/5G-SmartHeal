
import numpy as np


class PrecodingModel:
    def __init__(self, interference_level=0.15):
        self.interference_level = interference_level

    def calculate_efficiency(self, users, capacity):
        """
        Simplified ZF-inspired signal efficiency model.
        This is not a full physical-layer ZF implementation.
        """

        if capacity <= 0 or users <= 0:
            return 1.0

        load_ratio = users / capacity

        # Higher load increases interference pressure.
        interference = min(
            0.90,
            self.interference_level * load_ratio
        )

        # Simplified interference reduction factor.
        efficiency = 1.0 - interference

        return round(
            max(0.10, min(1.0, efficiency)),
            3
        )

    def calculate_effective_throughput(
        self, base_throughput, users, capacity
    ):
        efficiency = self.calculate_efficiency(
            users, capacity
        )

        load_factor = min(
            1.0,
            capacity / max(users, 1)
        )

        effective_throughput = (
            base_throughput * efficiency * load_factor
        )

        return round(effective_throughput, 2)
