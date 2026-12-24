# The MIT License (MIT)
#
# Copyright (c) 2020 ETH Zurich
#


# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import exputil
import time

local_shell = exputil.LocalShell()
max_num_processes = 6

# Check that no screen is running
if local_shell.count_screens() != 0:
    print("There is a screen already running. "
          "Please kill all screens before running this analysis script (killall screen).")
    exit(1)

# Re-create data directory
local_shell.remove_force_recursive("data")
local_shell.make_full_dir("data")
local_shell.make_full_dir("data/command_logs")

# Where to store all commands
commands_to_run = []

print("Generating commands for SMALL CONSTELLATION analysis (printing of routes and RTT over time)...")

# ------------------------------------------------------------
# 1) ROUTES + RTT (texto)
# ------------------------------------------------------------
# Bilbao to Paris with only GSL on starlink
commands_to_run.append(
 #  cd ../../satgenpy;  -m satgen.post_analysis.main_print_routes_and_rtt ../paper/satgenpy_analysis/data \
#../paper/satellite_networks_state/gen_data/starlink_550_small_test_isls_plus_grid \
#_ground_stations_top_100_algorithm_free_one_only_over_isls 1000 300 0 99 \
#> ../paper/satgenpy_analysis/data/command_logs/manual_starlink_small_test_isls_0_to_99.log 2>&1


cd ../../satgenpy; python -m satgen.post_analysis.main_print_routes_and_rtt \
../paper/satgenpy_analysis/data \
../paper/satellite_networks_state/gen_data/starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls \
1000 \
300 \
0 \
99 \
> ../paper/satgenpy_analysis/data/command_logs/manual_starlink_small_test_routes_0_to_99.log 2>&1



    #"cd ../../satgenpy; python3 -m satgen.post_analysis.main_print_routes_and_rtt "
    #"../paper/satgenpy_analysis/data ../paper/satellite_networks_state/gen_data"
    #"/starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls"
    #"1000 300 0 99 "
    #"> ../paper/satgenpy_analysis/data/command_logs/manual_starlink_small_test_routes_0_to_99.log 2>&1"

)

# ------------------------------------------------------------
# 2) ROUTES + RTT (gráfico)
# ------------------------------------------------------------
commands_to_run.append(
    "cd ../../satgenpy; python -m satgen.post_analysis.main_print_graphical_routes_and_rtt "
    "../paper/satgenpy_analysis/data ../paper/satellite_networks_state/gen_data/"
    "starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls"
    "1000 300 0 99 "
    "> ../paper/satgenpy_analysis/data/command_logs/manual_graphicla_Starlink_small_test_isls_plus_grid_0_to_99.log 2>&1"
)

# ------------------------------------------------------------
# 3) PATH ANALYSIS (constellation-level)
# ------------------------------------------------------------
duration_s = 300
for update_interval_ms in [50, 100, 1000]:
    commands_to_run.append(
        "cd ../../satgenpy; "
 	"python -m satgen.post_analysis.main_analyze_path "
        "../paper/satgenpy_analysis/data ../paper/satellite_networks_state/gen_data/starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls %d %d"
        "> ../paper/satgenpy_analysis/data/command_logs/constellation_comp_path_starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls_%dms_for_%ds.log "
	"2>&1" % (
	    update_interval_ms, duration_s,
            update_interval_ms, duration_s,
	)
    )

# ------------------------------------------------------------
# 4) RTT ANALYSIS (constellation-level)
# ------------------------------------------------------------
for update_interval_ms in [50, 100, 1000]:
    commands_to_run.append(
        "cd ../../satgenpy;"
	" python -m satgen.post_analysis.main_analyze_rtt "
        "../paper/satgenpy_analysis/data "
        "../paper/satellite_networks_state/gen_data/starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls %d %d"
        "> ../paper/satgenpy_analysis/data/command_logs/constelation_comp_rtt_starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls_%dms_for_%ds.log "
	"2>&1" % (
            update_interval_ms, duration_s,
            update_interval_ms, duration_s,
	)
    )

# ------------------------------------------------------------
# 5) TIME STEP PATH ANALYSIS
# ------------------------------------------------------------
commands_to_run.append(
    "cd ../../satgenpy;"
    " python -m satgen.post_analysis.main_analyze_time_step_path "
    "../paper/satgenpy_analysis/data "
    "../paper/satellite_networks_state/gen_data/starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls"
    "50,100,1000 300 "
    "> ../paper/satgenpy_analysis/data/command_logs/constellation_comp_time_step_path_starlink_550_small_test_isls_plus_grid_ground_stations_top_100_algorithm_free_one_only_over_isls_1000ms_for_300s.log "
    "2>&1"
)

# ------------------------------------------------------------
# RUN COMMANDS
# ------------------------------------------------------------
print("Running commands (at most %d in parallel)..." % max_num_processes)
for i, cmd in enumerate(commands_to_run):
    print(f"Starting command {i+1} out of {len(commands_to_run)}: {cmd}")
    local_shell.detached_exec(cmd)
    while local_shell.count_screens() >= max_num_processes:
        time.sleep(2)

# Awaiting final completion before exiting
print("Waiting completion of the last %d..." % max_num_processes)
while local_shell.count_screens() > 0:
    time.sleep(2)

print("Finished.")

