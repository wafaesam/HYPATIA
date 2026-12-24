import exputil


def main():
    local_shell = exputil.LocalShell()
    local_shell.remove_force_recursive("data")
    local_shell.make_full_dir("data")
    local_shell.remove_force_recursive("pdf")
    local_shell.make_full_dir("pdf")

    for traffic_mode in ["specific", "general"]:
        for movement in ["static", "moving"]:
            run_name = "run_%s_tm_pairing_starlink_1000_small_test_isls_none_%s" % (traffic_mode, movement)
            local_shell.make_full_dir("pdf/" + run_name)
            local_shell.make_full_dir("data/" + run_name)

            ### TCP ###
            # Flujo principal Tokyo→Barcelona (flow id = 0)
            #local_shell.perfect_exec(
            #    "cd ../../../ns3-sat-sim/simulator/contrib/basic-sim/tools/plotting/plot_tcp_flow; "
            #    "python plot_tcp_flow.py "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/runs/" + run_name + "/logs_ns3 "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/data/" + run_name + " "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/pdf/" + run_name + " "
            #    "0 " + str(1 * 1000 * 1000 * 1000),
            #    output_redirect=exputil.OutputRedirect.CONSOLE
            #)

            ### UDP ###
            # Flujo principal Tokyo→Barcelona (flow id = 0)
            #local_shell.perfect_exec(
            #    "cd ../../../ns3-sat-sim/simulator/contrib/basic-sim/tools/plotting/plot_udp_burst; "
            #    "python plot_udp_burst.py "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/runs/" + run_name + "/logs_ns3 "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/data/" + run_name + " "
            #    "../../../../../../../paper/ns3_experiments/traffic_matrix/pdf/" + run_name + " "
            #    "0 " + str(1 * 1000 * 1000 * 1000),			#pon de nuevo "0" + str(...
            #    output_redirect=exputil.OutputRedirect.CONSOLE
            #)

            ### Ping ###
            # Flujo principal Tokyo→Barcelona (flow id = 0)
            local_shell.perfect_exec(
                "cd ../../../ns3-sat-sim/simulator/contrib/basic-sim/tools/plotting/plot_ping; "
                "python plot_ping.py "
                "../../../../../../../paper/ns3_experiments/traffic_matrix/runs/" + run_name + "/logs_ns3 "
                "../../../../../../../paper/ns3_experiments/traffic_matrix/data/" + run_name + " "
                "../../../../../../../paper/ns3_experiments/traffic_matrix/pdf/" + run_name + " "
                "300 369 " + str(1 * 1000 * 1000 * 1000),
                output_redirect=exputil.OutputRedirect.CONSOLE
            )


if __name__ == "__main__":
    main()
