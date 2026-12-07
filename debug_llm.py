import config

print("MODEL:", repr(config.LLM_MODEL))
print("BASE URL:", repr(config.LLM_BASE_URL))
print("KEY:", (config.LLM_API_KEY or "MISSING")[:8]+ "...")