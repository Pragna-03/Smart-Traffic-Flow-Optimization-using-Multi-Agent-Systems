import traci
import time

# Start SUMO
traci.start(["sumo-gui", "-c", "config.sumocfg"])

step = 0

while step < 2000:

    traci.simulationStep()

    # Get all traffic lights
    for tl in traci.trafficlight.getIDList():

        # Get current phase
        phase = traci.trafficlight.getPhase(tl)

        # Get lanes controlled by signal
        lanes = traci.trafficlight.getControlledLanes(tl)

        total_vehicles = 0

        # Count vehicles
        for lane in lanes:
            total_vehicles += traci.lane.getLastStepVehicleNumber(lane)

        # Smart adaptive timing
        if total_vehicles > 10:

            # Increase green duration
            traci.trafficlight.setPhaseDuration(tl, 40)

        else:

            # Normal timing
            traci.trafficlight.setPhaseDuration(tl, 15)

        print("Signal:", tl,
              "Phase:", phase,
              "Vehicles:", total_vehicles)

    time.sleep(0.2)

    step += 1

traci.close()