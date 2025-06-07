from tools.unit_doubling_test import run_doubling_test
from tools.batch_doubling_tests import run_batch_doubling_tests
from tools.compare_sim_to_data import compare_simulation_to_data

#run_doubling_test(rho_pcm=37.6, expected_double_time=106, initial_power=1E4, time_step=0.1, num_doublings=4, ignore_first=1, verbose=True)

#run_batch_doubling_tests("data/doubling_tests.csv", time_step=0.1, ignore_first=-1, num_doublings=4)

compare_simulation_to_data("data/doubling_tests.csv", time_step=0.1, ignore_first=-1, num_doublings=4)

