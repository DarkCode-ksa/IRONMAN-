from physics import PhysicsModel
from kinematics import Kinematics
from environment import Environment
from morphing import MorphingSystem

class Simulator:
    def __init__(self, scenario):
        self.state = scenario['initial_state']
        self.duration = scenario['duration']
        self.dt = scenario['dt']
        self.physics = PhysicsModel()
        self.kin = Kinematics()
        self.env = Environment()
        self.morph = MorphingSystem()
    def run(self):
        t = 0
        while t < self.duration:
            rho = self.env.air_density(self.state['altitude'])
            forces = self.physics.compute_forces(self.state)
            self.state = self.morph.apply(self.state)
            self.state = self.kin.update_state(self.state, forces, self.dt)
            print(f"t={round(t,2)} | pos={self.state['position']:.2f} | vel={self.state['velocity']:.2f}")
            t += self.dt
