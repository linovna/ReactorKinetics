"""Lesson 3 - Change steam demand"""
from reactor_classes.reactor import Reactor

core = Reactor()  # create a new core

core.set_default_params()

core.settle()  # settle to equilibrium

core.simulate(duration=30, time_step=0.1)  # 30 second lead time to start graph

"""Core power is controlled by taking more steam from the plant. The resulting
temperature change should cause a power increase and we should eventually
return to the standard operating temperature."""
core.set_demand(4000.0e6)
core.simulate(duration=300, time_step=0.1)  # 5mins to establish some equilibrium

core.plot_demand()

core.plot_overview()
