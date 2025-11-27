class Environment:
    def air_density(self, altitude):
        return 1.225 * (1 - 0.000118 * altitude)
