# Fiber Optic Latency Simulator

A Python/Streamlit tool that compares signal latency between **solid-core** (glass) and **hollow-core** (air) fiber optic cable — and shows just how close real-world fiber networks already are to the physical speed-of-light limit.

**[Try the interactive version](https://bishek10.github.io/fiber_latency_simulator/)**

## The idea behind this

This project started as a random thought mid-conversation, not a planned build.

I was talking through how phone calls and the internet actually work — sampling, codecs, latency, the speed of light as a hard limit — and got stuck on one question: if light slows down going through glass, why does fiber optic cable use glass at all? Why not just... air? A dark pipe, basically, for light to bounce through instead of solid glass.

Turns out that's a real thing. **Hollow-core fiber.** Not some fringe concept either — Microsoft, AWS, and YOFC are actively racing to deploy it in 2026, mainly for AI data center interconnects and low-latency financial trading lines, because standard glass fiber slows light down by about 31% compared to air.

I wasn't trying to invent anything. Just followed a "wait, why not" thought and it turned out to line up with actual cutting-edge telecom infrastructure work happening right now. That's what made me want to build something around it instead of just leaving it as a fun fact.

## What it does

- Pick two cities, compares the great-circle distance between them (haversine formula)
- Calculates theoretical latency (pure speed-of-light-in-medium math) and realistic latency (accounting for route curvature and signal amplifier overhead) for both solid-core and hollow-core fiber
- Shows the percentage latency improvement hollow-core provides
- Visualizes the "race" between the two mediums
- Includes an interactive Shannon-Hartley bandwidth limit calculator (web version)

## The physics

- Light travels at ~299,792 km/s in a vacuum
- Glass has a refractive index of ~1.46, slowing light to ~205,000 km/s
- Air has a refractive index of ~1.0003 — almost no slowdown at all, ~299,700 km/s
- Real fiber routes aren't straight lines (they follow cable paths, ocean floors, existing infrastructure), and signal needs periodic amplification roughly every 80km — both factored into the "realistic" latency numbers here

## What's new in v2

- Interactive web version in `docs/`: spin a globe, pick two cities and watch the two signals race to scale
- Shannon-Hartley data rate view with bandwidth and noise sliders
- Fixed the amplifier delay: it was 0.02 ms each, about 130 times too high. It is now 0.00015 ms

## Tech stack

- Python
- Streamlit (UI)
- JavaScript and canvas (web version, no build step)
- Core modules: `haversine.py` (distance calc), `latency_calc.py` (physics/latency math), `app.py` (Streamlit interface)

## Running it locally

```bash
pip install streamlit
streamlit run app.py
```

## Status

Actively in progress. Next up: more realistic route modeling using actual submarine cable path data.