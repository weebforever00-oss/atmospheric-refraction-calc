# 🌅 Atmospheric Refraction Calculator

Models how Earth's atmosphere bends light from celestial objects, making them appear higher than they truly are.

## The Phenomenon

Atmospheric refraction means:
- The **Sun is visible ~2 minutes after it has geometrically set**
- Stars near the horizon appear **~0.5° higher** than their true position
- The Sun looks **flattened** at sunset due to differential refraction (dispersion)

## Features

- **Bennett's formula** refraction (accurate for altitude > 5°)
- **Saemundsson correction** for near-horizon observations
- **Iterative** apparent ↔ true altitude conversion
- **Sunrise/sunset timing** calculation with refraction correction
- **Atmospheric dispersion** discussion (why the Sun is flattened)

## Quick Start

```bash
python refraction.py
```

## Key Numbers

| Condition | Refraction |
|-----------|-----------|
| Horizon (0°) | ~34 arcmin |
| 1° altitude | ~24 arcmin |
| 5° altitude | ~10 arcmin |
| 45° altitude | ~1 arcmin |
| Zenith (90°) | ~0 arcmin |

## License

MIT
