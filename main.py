
def diagnose_cell(rsrp, sinr, prb, throughput):

    if rsrp <= -110:
        return "Possible coverage issue"

    elif sinr < 5:
        return "Possible interference"

    elif prb >= 85 and throughput < 20:
        return "Possible congestion"

    elif throughput < 10:
        return "Possible other bottleneck"

    else:
        return "Healthy"


if __name__ == "__main__":

    assert diagnose_cell(-85, 22, 45, 65) == "Healthy"
    assert diagnose_cell(-118, 3, 25, 2) == "Possible coverage issue"
    assert diagnose_cell(-78, -4, 40, 4) == "Possible interference"
    assert diagnose_cell(-80, 22, 98, 5) == "Possible congestion"
    assert diagnose_cell(-75, 25, 30, 2) == "Possible other bottleneck"

    print("All 5 tests passed!")

def recommend_action(diagnosis):

    if diagnosis == "Possible coverage issue":

        return "Check antenna tilt, azimuth and coverage."

    elif diagnosis == "Possible interference":

        return "Investigate interference, neighbouring cells and SINR."

    elif diagnosis == "Possible congestion":

        return "Investigate traffic demand, capacity and load balancing."

    elif diagnosis == "Possible other bottleneck":

        return "Investigate backhaul, configuration and core network."

    else:

        return "Continue routine monitoring."
