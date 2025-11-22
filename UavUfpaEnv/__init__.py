from gymnasium.envs.registration import register

register(
    id="UavUfpaEnv/UavUfpa-v0",
    entry_point="UavUfpaEnv.envs:UavUfpaEnv",
)
