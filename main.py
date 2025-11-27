from simulator import Simulator
from scenario_loader import load_scenario

def main():
    print('=== IRONMAN Simulation Framework ===')
    scenario = load_scenario('default')
    sim = Simulator(scenario)
    sim.run()

if __name__ == '__main__':
    main()
