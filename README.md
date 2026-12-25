# wattstacker-dc-wire-gauge

Minimal zero-dependency Python calculator + NEC-referenced copper resistance JSON dataset for sizing 12V/24V/48V DC solar and LiFePO4 battery cables.

## Usage
```bash
python3 wire_gauge_calc.py --volts 12.8 --amps 40 --feet 10 --max-drop 3.0
```

## Quick Reference (12V, 3% Max Drop, Round-Trip)
| Current | 5 ft Run | 10 ft Run | 15 ft Run |
|---|---|---|---|
| 10 A | 12 AWG | 10 AWG | 8 AWG |
| 20 A | 10 AWG | 8 AWG | 6 AWG |
| 40 A | 6 AWG | 4 AWG | 2 AWG |
| 100 A | 2 AWG | 1/0 AWG | 2/0 AWG |

Interactive browser calculator: [WattStacker Battery Bank & Solar Sizing](https://wattstacker.com/battery-bank-sizing/)
