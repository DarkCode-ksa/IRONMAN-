class PhysicsModel:
    def compute_forces(self, state):
        drag = 0.5 * state['velocity']**2 * 0.9
        lift = state['velocity'] * 0.3
        return {'drag': drag, 'lift': lift}
