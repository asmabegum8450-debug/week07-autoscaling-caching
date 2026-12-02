# 5–7 minute recording guide
0:00–1:30: Show README diagram, Redis EX=60, resource requests and HPA cooldown. Describe an actual audit correction if made; do not invent one.
1:30–3:00: Run the two curl commands, compare actual latency and headers, inspect TTL, show browser Network.
3:00–5:15: Show baseline HPA, apply load.yaml, watch CPU and replica count. Delete load after scale-up; show cooldown and scale-down. Allow extra time for metrics, or record separate clips with clear elapsed-time labels.
5:15–6:30: Explain how caching reduces repeated work and scaling handles uncached bursts. Discuss shared-cache dependency, TTL staleness, and resource cost. Report actual results.
