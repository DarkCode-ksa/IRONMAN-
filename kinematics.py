class Kinematics:
    def update_state(self, state, forces, dt=0.01):
        accel = (forces['lift'] - forces['drag']) * 0.01
        new_velocity = state['velocity'] + accel * dt
        new_position = state['position'] + new_velocity * dt
        return {'velocity': new_velocity, 'position': new_position}
