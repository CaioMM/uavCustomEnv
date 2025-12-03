from gymnasium.envs.registration import register

register(
    id="UavUfpa-v0",
    entry_point="UavUfpaEnv.envs:UavUfpaEnv",
)
