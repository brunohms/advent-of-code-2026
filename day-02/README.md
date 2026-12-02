# Solution

The idea here is to count how many 'waypoints' have between the current waypoint and the next in the program.

```
roygbvroygbv...
^ robot always starts at the red waypoint
```

If the program has a first instruction of `y` the robot would move `2` units as follows:

```
roygbvroygbv...
  ^ robot is now here
```

## First Star

The first start is to simply count the distance of each letter on the input, from the current waypoint.

The solution can be found [here.](star-01.py)

## Second Star

The second star requires reordering the program so that the robot travel as far as possible. Since the robot starts at the red waypoint the fartherst distance would b red. After that we need to go back on the oposite direction of the waypoints.
So we rewrite the program, to consider waypoints in the following order `rvbgyo`.
After that we just run the counting from start 1.

The solution can be found [here.](star-02.py)
