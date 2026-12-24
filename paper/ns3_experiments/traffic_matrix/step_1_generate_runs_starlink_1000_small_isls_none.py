#!/usr/bin/env python3

import exputil
import networkload
import random

local_shell = exputil.LocalShell()

# Clean-up
local_shell.remove_force_recursive("runs")
local_shell.remove_force_recursive("pdf")
local_shell.remove_force_recursive("data")

for traffic_mode in ["specific", "general"]:
    for movement in ["static", "moving"]:

        # Prepare run directory
        run_dir = "runs/run_" + traffic_mode + "_tm_pairing_starlink_1000_small_test_isls_none_" + movement
        local_shell.remove_force_recursive(run_dir)
        local_shell.make_full_dir(run_dir)

        # config_ns3.properties
        local_shell.copy_file("templates/template_config_ns3.properties", run_dir + "/config_ns3.properties")
        local_shell.sed_replace_in_file_plain(
            run_dir + "/config_ns3.properties",
            "[SATELLITE-NETWORK-FORCE-STATIC]",
            "true" if movement == "static" else "false"
        )

        # logs_ns3
        local_shell.make_full_dir(run_dir + "/logs_ns3")
        local_shell.write_file(run_dir + "/.gitignore", "logs_ns3")

        # Traffic selection
        if traffic_mode == "specific":

            # Base pair for Starlink small
            base_from = 300
            base_to = 369

            # Create initial reciprocal pairing
            random.seed(123456789)
            random.randint(0, 100000000)
            seed_from_to = random.randint(0, 100000000)

            a = set(range(300, 400))
            a.remove(base_from) #
            a.remove(base_to)

            initial_list_from_to = [(base_from, base_to), (base_to, base_from)]
            initial_list_from_to = initial_list_from_to + networkload.generate_from_to_reciprocated_random_pairing(
                list(a),
                seed_from_to
            )

            # Find conflicting satellites from satgenpy_analysis
            satellite_conflicts_set = set()
            with open(
                "../../satgenpy_analysis/data/"
                "starlink_1000_small_test_isls_none_ground_stations_top_1000_algorithm_free_one_only_gs_relays/"
                "1000ms_for_300s/manual/data/networkx_path_300_to_369.txt", "r"
            ) as f_in:

                # Every reachable path, add to the set the source and destination
                # satellite (index 1, and second to last)

                for line in f_in:
                    line = line.strip()
                    path_str = line.split(",")[1]
                    if path_str != "Unreachable":
                        path = path_str.split("-")
                        satellite_conflicts_set.add(int(path[1]))
                        satellite_conflicts_set.add(int(path[-2]))
            satellite_conflicts = list(satellite_conflicts_set)

            # Filter conflicting pairs
            # Now we need to remove the pairs which are sharing at any
            # point the source / destination satellite of a path between base_from and base_to
            conflicting_pairs = []
            non_conflicting_pairs = [(base_from, base_to), (base_to, base_from)]

            local_shell.make_full_dir("extra_satgenpy_analysis_data")

            for p in initial_list_from_to[2:]:  # Of course excluding the starting (base_from, base_to) and (base_to, base_from) pairs

                # Resulting path filename
                resulting_path_filename = (
                    "extra_satgenpy_analysis_data/"
                    "starlink_1000_small_test_isls_none_ground_stations_top_1000_algorithm_free_one_only_gs_relays/"
                    "1000ms_for_300s/manual/data/networkx_path_" + str(p[0]) + "_to_" + str(p[1]) + ".txt"
                )

                # Generate the path file if it does not exist yet (expensive)
                if not local_shell.file_exists(resulting_path_filename):
                    local_shell.perfect_exec(
                        "cd ../../../satgenpy; python -m satgen.post_analysis.main_print_routes_and_rtt "
                        "../paper/ns3_experiments/traffic_matrix/extra_satgenpy_analysis_data "
                        "../paper/satellite_networks_state/gen_data/"
                        "starlink_1000_small_test_isls_none_ground_stations_top_1000_algorithm_free_one_only_gs_relays "
                        "1000 300 " + str(p[0]) + " " + str(p[1])
                    )

                # Open the path file
                print(resulting_path_filename) ####################################################################
                with open(resulting_path_filename, "r") as f_in:

                    # If any of its paths have a source or destination satellite which is one of the conflicts,
                    # then it is a conflict and the pair is not added
                    conflict = False
                    for line in f_in:
                        path_str = line.split(",")[1].strip()   # ################## Sin .strip() salta el error Traceback (most recent call last):
                                                                # if int(path[1]) in satellite_conflicts or int(path[-2]) in satellite_conflicts:
                                                                # IndexError: list index out of range ################
                        print(path_str)
                        if path_str != "Unreachable":
                            path = path_str.split("-")
                            if int(path[1]) in satellite_conflicts or int(path[-2]) in satellite_conflicts:
                                conflict = True

                    if conflict:
                        conflicting_pairs.append(p)
                    else:
                        non_conflicting_pairs.append(p)

            print("NON CONFLICTING PAIRS:")
            print(non_conflicting_pairs)

            list_from_to = non_conflicting_pairs

        elif traffic_mode == "general":

            base_from = 300
            base_to = 369

            random.seed(123456789)
            random.randint(0, 100000000)
            seed_from_to = random.randint(0, 100000000)

            a = set(range(300, 400))
            a.remove(base_from)
            a.remove(base_to)

            list_from_to = [(base_from, base_to), (base_to, base_from)]
            list_from_to = list_from_to + networkload.generate_from_to_reciprocated_random_pairing(
                list(a),
                seed_from_to
            )

        else:
            raise ValueError("Unknown traffic mode: " + traffic_mode)

	## TCP
        # Write schedule
        networkload.write_schedule(
            run_dir + "/schedule_starlink_1000_small_test_isls_none.csv",              #isls_none_tcp
        #    #run_dir + "/udp_burst_schedule_starlink_isls_none.csv",		      #isls_none_udp
            len(list_from_to),
            list_from_to,
            [1000000000000] * len(list_from_to),
            [0] * len(list_from_to)
        )


	#UDP
        #with open(run_dir + "/udp_burst_schedule_starlink_1000_small_test_isls_none.csv", "w") as f:
         #   burst_id = 0
         #   for (src, dst) in list_from_to:
         #       f.write("%d,%d,%d,%.10f,%d,%d,,\n" % (
         #           burst_id, src, dst,
         #           10.0,           # tasa en Mbps, igual que gsl_data_rate_megabit_per_s
         #           0,              # start_time_ns
         #           300000000000    # duration_ns
         #       ))
         #       burst_id += 1


        # UDP   MAL
#        with open(run_dir + "/udp_burst_schedule_starlink_isls_none.csv", "w") as f:
#            burst_id = 0
#            for (src, dst) in list_from_to:
#                start_ns = 0
#                duration_ns = 300000000000
#                rate_Mbps = 10
#                packet_size_bytes = 1400
#                burst_size_packets = 1000
#                f.write(f"{burst_id},{src},{dst},{start_ns},{duration_ns},{rate_Mbps},{packet_size_bytes},{burst_size_packets}\n")
#                burst_id += 1


print("Success")

