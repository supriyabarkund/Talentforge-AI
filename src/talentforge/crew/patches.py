try:
    import crewai.llms.cache as crew_cache

    # Disable insertion of cache_breakpoint
    crew_cache.mark_cache_breakpoint = lambda message: message

    print("CrewAI cache_breakpoint patch applied.")

except Exception as e:
    print(e)