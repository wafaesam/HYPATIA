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

# Latitude and longitude of endpoints
tokyo_latitude_longitude = (35.6895, 139.6917)
barcelona_latitude_longitude = (41.3888, 2.1590)

# Grid size (+ 2 because also along border an extra padding is added)
# Puedes ajustar estos valores si quieres más densidad
num_latitude = 20
num_longitude = 40

delta_latitude = (tokyo_latitude_longitude[0] - barcelona_latitude_longitude[0]) / float(num_latitude)
delta_longitude = (tokyo_latitude_longitude[1] - barcelona_latitude_longitude[1]) / float(num_longitude)

# Open file
with open("ground_stations_tokyo_barcelona_grid.basic.txt", "w+") as f_out:

    # Tokyo (source)
    f_out.write("0,Tokyo,%.10f,%.10f,0\n" % (tokyo_latitude_longitude[0], tokyo_latitude_longitude[1]))

    # Grid of waypoints
    num_added = 1
    for i in range(-1, num_latitude + 2):
        for j in range(-1, num_longitude + 2):
            # Skip endpoints (Tokyo and Barcelona)
            if not ((i == 0 and j == 0) or (i == num_latitude and j == num_longitude)):
                f_out.write("%d,Waypoint-%d,%.10f,%.10f,0\n" % (
                    num_added,
                    num_added,
                    tokyo_latitude_longitude[0] - i * delta_latitude,
                    tokyo_latitude_longitude[1] - j * delta_longitude
                ))
                num_added += 1

    # Barcelona (destination)
    f_out.write("%d,Barcelona,%.10f,%.10f,0\n" % (
        num_added,
        barcelona_latitude_longitude[0],
        barcelona_latitude_longitude[1]
    ))
