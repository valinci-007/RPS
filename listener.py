import traci

class SOCListener(traci.StepListener):

    def step(self, vid):
        print("SOC of the vehicle is : ", traci.vehicle.getParameter(vid, "device.battery.actualBatteryCapacity"))

        return True
