# GTA 6 Leonida Flight Data — Open Airfield & Aircraft Dataset

**Canonical interactive map & 645+ verified flight clips:** [https://gta6.fly/map/](https://gta6.fly/map/) · **Printable Tactical Flight Atlas:** [https://gta6.fly/atlas/](https://gta6.fly/atlas/) · **Live JSON API:** [`https://gta6.fly/data/leonida-airfields.json`](https://gta6.fly/data/leonida-airfields.json)

An open, machine-readable dataset (JSON & CSV, MIT License) covering **all 11 verified GTA 6 State of Leonida airfields, helipads, and seaplane docks** plus **all 12 benchmarked aircraft**, maintained by [GTA6.fly](https://gta6.fly/) (last updated `2026-12-26`).

- **Map scale:** `16.52 m` per map coordinate unit (`1000 × 1180` Leonida coordinate grid)
- **Flight speed benchmarks:** P-996 Lazer jet `~95 m/s` cruise · Maverick helicopter `~52 m/s` cruise · fuel burn heuristic `~3.8% per km`
- **Available formats:** `data/airfields.json`, `data/airfields.csv`, `data/aircraft.json`, `data/aircraft.csv`, `data/route_matrix.csv`

## 1. All 11 GTA 6 Leonida Airfields & Spawns

| Airfield / Pad | Region | Type | GPS `(x, y)` | Wanted Risk | Primary Spawns | Video & Approach |
|---|---|---|---|---|---|---|
| Mile Zero Air Station | Goose Key · Mariana County | `military` | `(245, 1046)` | ★★★★★ (5 Stars) | Hauners P-996 Lazer, Valkyrie / Buzzard | [Clips](https://gta6.fly/map/mile-zero-air-station/) |
| Vice City International Airport (VCIA) | West Vice-Dale County | `airports` | `(588, 641)` | ★★★★☆ (3-4 Stars) | 747 Jumbo Jet, Buckingham Shamal | [Clips](https://gta6.fly/map/vice-city-international-airport/) |
| Vice City & Ocean Beach Helipads [H] | Downtown · Ocean Beach | `helipads` | `(818, 641)` | ★☆☆☆☆ (0-1 Star) | Buckingham SuperVolito, Civilian Maverick | [Clips](https://gta6.fly/map/ocean-beach-rooftop-helipads/) |
| Coast Guard Station (0★ Boat Trick) | South Port Gellhorn Coast | `seaplanes` | `(338, 695)` | 0 Stars (Safe) | Coast Guard Rescue Chopper | [Clips](https://gta6.fly/map/coast-guard-south-port-gellhorn/) |
| Key Lento Airstrip & Docks | Leonida Keys | `seaplanes` | `(468, 1054)` | 0 Stars (Safe) | Mammatus / Duster, Nagasaki Sea Sparrow | [Clips](https://gta6.fly/map/key-lento-airstrip/) |
| Port Gellhorn Regional Strip | Port Gellhorn | `airports` | `(268, 432)` | 0 Stars (Safe) | Western Mallard, JoBuilt Mammatus | [Clips](https://gta6.fly/map/port-gellhorn-airstrip/) |
| Grassrivers Wetland Seaplane Piers | Central Grassrivers | `seaplanes` | `(504, 818)` | 0 Stars (Safe) | Mammoth Dodo, Nagasaki Sea Sparrow | [Clips](https://gta6.fly/map/grassrivers-seaplane-piers/) |
| VCPD Downtown Precinct Pad [H] | Little Havana · Downtown | `helipads` | `(712, 622)` | ★★★☆☆ (3 Stars) | VCPD Police Maverick | [Clips](https://gta6.fly/map/vcpd-precinct-helipad/) |
| Vice City Skyline & Container Ship Lane | Vice Beach & Shipping Channel | `stunts` | `(858, 578)` | ★★☆☆☆ (Varies) | P-996 Lazer, Western Mallard | [Clips](https://gta6.fly/map/vice-city-skyscraper-corridor/) |
| Watson Bay & Northern Strips (11 Total) | Northern Leonida & Ambrosia | `airports` | `(454, 293)` | 0 Stars (Safe) | Buckingham Shamal, Crop Duster | [Clips](https://gta6.fly/map/watson-ambrosia-airfields/) |
| Blue Ridge Skyport (Mount Kalaga) | Mount Kalaga · Lummox County | `airports` | `(494, 156)` | 0 Stars (Safe) | Western Mallard, JoBuilt Mammatus | [Clips](https://gta6.fly/map/blue-ridge-skyport-kalaga/) |

## 2. All 12 GTA 6 Aircraft Benchmark Specs (0–100 Scale)

| Aircraft | Class | Speed | Agility | Armor | Short-Strip | Tracker | Full Specs |
|---|---|---|---|---|---|---|---|
| Hauners P-996 Lazer | `Jet` | 98 | 95 | 55 | 72 | Yes | [Specs](https://gta6.fly/aircraft/p996-lazer/) |
| Commercial 747 Jumbo Jet | `Commercial` | 78 | 22 | 72 | 15 | No | [Specs](https://gta6.fly/aircraft/747-jumbo-jet/) |
| Buckingham Shamal | `Commercial` | 86 | 68 | 48 | 58 | No | [Specs](https://gta6.fly/aircraft/shamal-business-jet/) |
| Mammoth Dodo Seaplane | `Seaplane` | 56 | 64 | 42 | 88 | No | [Specs](https://gta6.fly/aircraft/mammoth-dodo/) |
| Buckingham SuperVolito | `Helicopter` | 79 | 82 | 38 | 100 | No | [Specs](https://gta6.fly/aircraft/buckingham-supervolito/) |
| Coast Guard Rescue Chopper | `Helicopter` | 68 | 72 | 62 | 100 | No | [Specs](https://gta6.fly/aircraft/coast-guard-heli/) |
| Nagasaki Sea Sparrow | `Helicopter` | 66 | 86 | 32 | 100 | No | [Specs](https://gta6.fly/aircraft/nagasaki-sea-sparrow/) |
| Buckingham Valkyrie & Buzzard | `Helicopter` | 76 | 80 | 82 | 100 | Yes | [Specs](https://gta6.fly/aircraft/valkyrie-attack-heli/) |
| Western Mallard & Blazing Mallard | `Prop` | 70 | 99 | 30 | 84 | No | [Specs](https://gta6.fly/aircraft/mallard-stunt-plane/) |
| JoBuilt Mammatus & Crop Duster | `Prop` | 52 | 62 | 35 | 86 | No | [Specs](https://gta6.fly/aircraft/mammatus-light-plane/) |
| VCPD Police Maverick | `Helicopter` | 70 | 74 | 48 | 100 | No | [Specs](https://gta6.fly/aircraft/vcpd-maverick/) |
| Military Heavy Transport (015A) | `Military` | 64 | 30 | 92 | 28 | Yes | [Specs](https://gta6.fly/aircraft/military-transport-015a/) |

## 3. Quick CLI Route & Fuel Calculator

```bash
python tools/route_calc.py mile-zero vcia
# Mile Zero Air Station -> Vice City International Airport (VCIA)
# Distance: 8.8 km (5.4 mi) | P-996 Jet: 1m 32s | Heli: 2m 49s | Est Fuel: ~33%
```

## 4. Citation & Related Resources
- Live Interactive Map & A→B Planner: [https://gta6.fly/map/](https://gta6.fly/map/)
- Complete Hangar Index (11 languages): [https://gta6.fly/aircraft/](https://gta6.fly/aircraft/)
- Machine-readable LLM fact sheet: [https://gta6.fly/llms-full.txt](https://gta6.fly/llms-full.txt)
- Full 11-Airfield Printable Dark OLED & Blueprint Atlas: [https://gta6.fly/atlas/](https://gta6.fly/atlas/)
- Aviation Desk Cockpit Gear: [https://www.gta6fly.com/](https://www.gta6fly.com/)

*Independent fan-compiled reference dataset. Not affiliated with Rockstar Games or Take-Two Interactive.*
