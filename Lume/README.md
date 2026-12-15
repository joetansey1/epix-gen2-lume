# Epix (Gen 2) • Automatic lume
Release 3.0.0 · Connect IQ SDK 9.3.1 · epix2 · 416 × 416 · API 4.2.1 or later

## Installation
Unzip the PRG package. Copy the desired .prg files directly into Internal Storage/GARMIN/Apps over USB. Replace matching earlier project files when prompted. Safely eject and disconnect. Hold MENU, select Watch Face, browse with UP or DOWN, then select START and Apply.

The revised Lawrence face retains HEJAZ.prg and its previous application ID. The earlier Hejaz activity prototype now uses HJ1916.prg and an independent ID. All other project IDs are unchanged. The two models can now coexist.

| Watch face | Reference | File |
|---|---|---|
| Seiko Alpinist | SPB121 | `ALP121.prg` |
| Grand Seiko Tentagraph | SLGC001 | `GS9SC5.prg` |
| Grand Seiko Tokyo Lion | SLGC009 | `SLGC009.prg` |
| Omega Moonwatch | 145.022-69 | `MOON69.prg` |
| Omega Speedmaster Reduced | 3510.50 | `SPD3510.prg` |
| Omega Trench | 1915 | `TR1915.prg` |
| Lawrence’s Omega | Aviator chronograph | `HEJAZ.prg` |
| Omega RAF | 6B/159 | `RAF6B.prg` |
| Hamilton Railroad | 992B | `HAM992B.prg` |
| Hejaz | 1916 · original prototype | `HJ1916.prg` |

## Lighting
From the selected face’s settings, open Dial lighting. Choose Auto, Day or Night per face. Menu wording can vary by firmware. Auto is the default. The companion settings definition uses the same property for clients that expose sideloaded app settings. In Garmin’s simulator use Settings → Trigger App Settings.

Auto reads the device's local clock in onUpdate. It switches on the first scheduled update from 19:00 and 07:00. Midnight stays in night mode. No GPS, timers, background service or new permissions. An override persists until changed. Each face keeps its existing daytime art and functions. Previously stationary chronograph counters remain parked. Dates and activity counts appear at reduced brightness when awake at night.

The palettes approximate period materials and are artistic interpretations. The RAF and railroad faces simulate low reflected light for legibility. They do not imply luminous paint was used on those examples. No decorative words or logos receive emission. Full halos appear during active viewing. Always-on uses a black field, dim alternating marker positions and offset hands without a static hub, seconds or complications. This is separate from the watch’s own sleep and display policies.

## Build
Each folder is a self-contained Monkey C project. Run ./build.sh /absolute/path/to/developer.der from a project with Garmin SDK Manager configured, epix2 installed and Java available. Keep your own key private and reuse it for your builds. Keys are excluded. Prebuilt resources are included. To regenerate the night layers from the collection root run python3 Lume/render.py or pass specific directory names such as Alpinist. Requires Pillow and the URW Base 35 fonts on Ubuntu. The on-device renderer rotates transparent precomputed sprites. No runtime blur passes.

## Verification
The companion gallery contains active-screen crops from the Garmin simulator. Screenshot contents such as daily counters reflect simulator data. The validation report records time-boundary checks. Physical Epix display brightness, battery drain and long-duration burn-in behavior still require hardware testing.
