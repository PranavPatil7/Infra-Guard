class FirmwareV1:
    def control_temperature(self, battery_temp):
        if battery_temp > 85:
            return "Cooling ON"
        return "Cooling OFF"


class FirmwareV2:
    def control_temperature(self, battery_temp):
        if battery_temp > 75:
            return "Cooling ON"
        return "Cooling OFF"