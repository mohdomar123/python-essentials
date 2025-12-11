# sandvik_utils.py
import random

class SandvikLibrary:
    def calculate_drill_efficiency(self, penetration_rate, energy_input):
        """
        Calculate drilling efficiency as penetration rate per unit energy.
        penetration_rate: mm/min
        energy_input: kWh
        """
        return round(penetration_rate / energy_input, 2)

    def predict_tool_wear(self, cutting_speed, feed_rate, material_hardness):
        """
        Predict tool wear index based on machining parameters.
        Higher speed/feed and harder material increase wear.
        """
        wear_index = (cutting_speed * 0.5 + feed_rate * 0.3) * (material_hardness / 100)
        return round(wear_index, 2)

    def simulate_crusher_output(self, feed_size, reduction_ratio):
        """
        Simulate crusher output size based on feed size and reduction ratio.
        """
        return round(feed_size / reduction_ratio, 2)

    def check_machine_status(self):
        """
        Randomly simulate machine status (Running/Stopped).
        """
        return random.choice(["Running", "Stopped"])
