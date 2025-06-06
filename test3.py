"""Lesson 3 - Change steam demand"""
from reactor.reactor import Reactor

core1 = Reactor()  # create a new core

core1.set_example_thermal_params()

core1.settle()  # settle to equilibrium

core1.simulate(duration=30, time_step=0.1)  # 30 second lead time to start graph

"""Core power is controlled by taking more steam from the plant. The resulting
temperature change should cause a power increase and we should eventually
return to the standard operating temperature."""
core1.set_demand(4000.0E6)
core1.simulate(duration=300, time_step=0.1)  # 5mins to establish some equilibrium

core1.plot_rho()
core1.plot_power()
core1.plot_precursors()
core1.plot_temperature()

core1.plot_demand()
