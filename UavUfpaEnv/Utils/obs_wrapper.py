import numpy as np
def wrap_observation(observation):
    """
    Wraps the raw observation in a flattened format
    suitable for RL algorithms.
    
    Args:
        observation (dict): Raw observation from the environment.

    Returns:
        np.ndarray: Flattened observation array.
    """

    print(observation)
