# Epix Gen 2 Lume

Ten analog watch faces for the **Garmin epix (Gen 2) family’s round 416 × 416 AMOLED display**. Each face has its own Connect IQ project, daytime dial and night treatment. At night, the Alpinist’s cathedral hands and seconds pip glow while its green dial and gold lettering fade into the background.

| Alpinist · Day | Alpinist · Night |
|:---:|:---:|
| ![Alpinist by day](Lume/Screenshots/Alpinist-Day.png) | ![Alpinist at night](Lume/Screenshots/Alpinist-Night.png) |

[Download the ten PRGs](builds/Epix-Lume-PRGs.zip?raw=true) · [Compare all faces](#gallery) · [Simulator results](Lume/Validation.md)

## Compatibility

The included binaries target **`epix2`** (standard and Sapphire, non-Pro) at **416 × 416 pixels**. The layouts use fixed pixel coordinates. Other resolutions are unsupported. A different Garmin target, including the 47 mm epix Pro, needs a separate build and testing even when its screen has the same resolution.

## Install on the watch

1. Download and extract the [PRG archive](builds/Epix-Lume-PRGs.zip?raw=true).
2. Connect the watch with a USB data cable. In file transfer mode, open **Internal Storage → GARMIN → Apps**.
3. Copy the desired `.prg` files into that folder. Eject and disconnect the watch.
4. From the time display, hold **MENU**, select **Watch Face**, browse with **UP** or **DOWN**, then press **START → Apply**.

Each face has a separate app ID. When updating an earlier build, Lawrence keeps `HEJAZ.prg`. The original Hejaz activity prototype now uses `HJ1916.prg`.

## Dial lighting

Choose **Auto**, **Day** or **Night** in the selected face’s settings. Auto uses the watch’s local clock. Day starts at 07:00 and night starts at 19:00 on the next scheduled display update. No GPS, background task or additional permissions are required.

Pre-rendered halos soften the edges of luminous hands and markers. Dates and activity counters remain readable at lower brightness. Always-on mode uses a separate sparse display with shifting markers and hands. [View the RAF always-on example](Lume/RAF-Always-On.png).

## Gallery

These are 416 × 416 crops from the Garmin Connect IQ simulator. The analog designs are visual interpretations. The chronograph registers are parked at zero, the Alpinist compass scale is fixed, and running seconds advance once per second while awake. The RAF and railroad faces use a dim reading-light effect.

### [Seiko Alpinist · SPB121](Alpinist/)

`ALP121.prg` · Green lume in the cathedral hands, hour dots and seconds pip.

| Day | Night |
|:---:|:---:|
| ![Seiko Alpinist by day](Lume/Screenshots/Alpinist-Day.png) | ![Seiko Alpinist at night](Lume/Screenshots/Alpinist-Night.png) |

### [Grand Seiko Tentagraph · SLGC001](Tentagraph/)

`GS9SC5.prg` · Cool mint hand inserts and hour plots, with a dim date at 4:30.

| Day | Night |
|:---:|:---:|
| ![Grand Seiko Tentagraph by day](Lume/Screenshots/Tentagraph-Day.png) | ![Grand Seiko Tentagraph at night](Lume/Screenshots/Tentagraph-Night.png) |

### [Grand Seiko Tokyo Lion · SLGC009](Lion/)

`SLGC009.prg` · Pale green faceted markers and hands. The two chronograph registers remain at rest.

| Day | Night |
|:---:|:---:|
| ![Grand Seiko Tokyo Lion by day](Lume/Screenshots/Lion-Day.png) | ![Grand Seiko Tokyo Lion at night](Lume/Screenshots/Lion-Night.png) |

### [Omega Moonwatch · 145.022-69](Moon/)

`MOON69.prg` · Warm yellow-green hour bars and hand inserts. Running seconds at nine.

| Day | Night |
|:---:|:---:|
| ![Omega Moonwatch by day](Lume/Screenshots/Moon-Day.png) | ![Omega Moonwatch at night](Lume/Screenshots/Moon-Night.png) |

### [Omega Speedmaster Reduced · 3510.50](Reduced/)

`SPD3510.prg` · Soft green batons and running seconds at three.

| Day | Night |
|:---:|:---:|
| ![Omega Speedmaster Reduced by day](Lume/Screenshots/Reduced-Day.png) | ![Omega Speedmaster Reduced at night](Lume/Screenshots/Reduced-Night.png) |

### [Omega Trench · 1915](Trench/)

`TR1915.prg` · Warm luminous numerals and skeleton hand inserts.

| Day | Night |
|:---:|:---:|
| ![Omega Trench by day](Lume/Screenshots/Trench-Day.png) | ![Omega Trench at night](Lume/Screenshots/Trench-Night.png) |

### [Lawrence’s Omega · Aviator chronograph](Lawrence/)

`HEJAZ.prg` · Muted yellow-green numerals and open-ring hands.

| Day | Night |
|:---:|:---:|
| ![Lawrence’s Omega by day](Lume/Screenshots/Lawrence-Day.png) | ![Lawrence’s Omega at night](Lume/Screenshots/Lawrence-Night.png) |

### [Omega RAF · 6B/159](RAF/)

`RAF6B.prg` · Subdued blue-gray reflected-light effect for the pilot dial.

| Day | Night |
|:---:|:---:|
| ![Omega RAF by day](Lume/Screenshots/RAF-Day.png) | ![Omega RAF at night](Lume/Screenshots/RAF-Night.png) |

### [Hamilton Railroad · 992B](Rail/)

`HAM992B.prg` · A warm reading light effect on the spade hands and hour ticks.

| Day | Night |
|:---:|:---:|
| ![Hamilton Railroad by day](Lume/Screenshots/Rail-Day.png) | ![Hamilton Railroad at night](Lume/Screenshots/Rail-Night.png) |

### [Hejaz · 1916 · original prototype](Hejaz/)

`HJ1916.prg` · Faint green markers and dim activity counters.

| Day | Night |
|:---:|:---:|
| ![Hejaz by day](Lume/Screenshots/Hejaz-Day.png) | ![Hejaz at night](Lume/Screenshots/Hejaz-Night.png) |

## Build from source

Install [Garmin Connect IQ SDK Manager](https://developer.garmin.com/connect-iq/sdk/), select an SDK and download the `epix2` device profile. The project was compiled on Ubuntu using SDK 9.3.1 and Java 21. The minimum Connect IQ API level is 4.2.1.

With Java on your PATH, run the build script from any face directory using your own Connect IQ signing key.

```bash
cd Alpinist
./build.sh /absolute/path/to/developer.der
```

The compiled file is written to `bin/`. Keep signing keys outside the repository. All graphical resources are included. To regenerate the night artwork, install Python 3, Pillow and the URW Base 35 fonts on Ubuntu, then run `python3 Lume/render.py` at the repository root.

## Testing and attribution

All ten builds have been exercised in the epix2 simulator at 19:00, midnight and 07:00. See [the validation notes](Lume/Validation.md) for scope, repeat tests and limitations. Real-world battery life and long-term AMOLED behavior remain unverified.

This is an independent enthusiast project. Watch and manufacturer names and marks belong to their respective owners. No affiliation or endorsement is implied.
