import numpy as np
def rewardFunc(uavs, numEndnodes, numUavsTotal):
    snr_values = np.zeros(numEndnodes)
    numUavsActive = 0.0

    for uav in uavs:
        snr_values = np.vstack((snr_values, np.array(list(uav.snr.values()))))
        numUavsActive += 1

    snrMax = 10
    snr_values = snr_values[1, :]  # Remove the initial zero row
    if len(uavs) == 1:
        objective1 = np.mean(snr_values)/snrMax
        print(f"SNR values: {snr_values}. Obj1: {objective1}")
    else:
        snr_values_max = np.max(snr_values, axis=0)
        objective1 = np.mean(snr_values_max)/snrMax
        print(f"SNR values: {snr_values_max}. Obj1: {objective1}")
    # print(f"Objective 1 (SNR): {objective1}")
    # return objective1
    objective2 = 1 - (numUavsActive / numUavsTotal)

    w = 0.8

    # print(f"Objective 1 (SNR): {objective1}")
    # print(f"Objective 2 (UAVs): {objective2}")
    return (- w * objective1 - (1 - w) * objective2)