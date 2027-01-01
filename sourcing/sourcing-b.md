# Sourcing B: hydraulics, legs, load pins (searched 31 Dec 2026, 6 web calls)
Pages were read through a summary tool, so recheck every figure with the seller. Prices on trade listings are unreliable. "To confirm" means not on any page opened.

## Confirmed on a page
| Part | Source | What the page states | Fit to the design | URL |
|---|---|---|---|---|
| Lift ram, telescope ram, leg cylinders | Shri Maaruthi Hydraulics, 3rd Cross, 21a, Mari Malai Adigal Nagar, Peelamedu, Coimbatore 641004 | "Industrial Hydraulic Cylinders": bore 25 to 300 mm, stroke 3 to 5000 mm, 400 bar, mild steel. Also lists trunnion, clevis, eye and flange mounted types | Range covers 70 mm bore and 920 mm stroke, made to order. No model number, mass or drawing | https://www.shrimaaruthihydraulics.com/hydraulic-cylinder.html |
| Cylinder, near standard size | Same | "Iron Hydraulic Cylinder": bore 63, rod 45, stroke 50 to 500 mm, mass listed 100 kg (doubtful) | Stroke too short for the legs | Same |
| Power pack | Same | Lists hydraulic power packs and 12/24 V DC packs, no ratings | Quote needed | Same |
| Load pin | Magtrol LB 200 series, India site | LB 213: 20 kN, 25 mm diameter. LB 214: 50 kN, 35 mm diameter. IP66, 150% admissible overload, 5 to 12 V DC, full bridge 0.5/1/1.8 mV/V | Prefer LB 214. 20 kN leaves too little margin at present mass. Needs an amplifier. Length to confirm from data sheet | https://www.magtrol.com/india/product/load-measuring-pins/ (data sheet: https://www.magtrol.com/india/wp-content/uploads/lb-series.pdf , not opened) |
| PTO step up gearbox for pump (REFERENCE ONLY, Australian seller) | Hydraulic.Online, Queensland, KM600 | 3:1, 1 3/8 inch 6 spline input, SAE A or Group 2 pump mount, 10 kW, sustained 40 L/min at 1800 psi (124 bar), mass 5.8 or 9 kg (page disagrees with itself) | Use as a size guide for an Indian equivalent. 180 bar is NOT confirmed | https://www.hydraulic.online/Pto-Speed-Increase-Gearbox-Up-To-70lpm-Hydraulic-Pump-Italian-Quality-p58088785 |

## Other Coimbatore leads (found in search, pages NOT opened)
- Teutonic Hydraulic, cylinders: https://teutonichydraulics.com/ and power packs: https://www.teutonic.co.in/hydraulic-cylinder.html
- Hydromans, power packs and cylinders: https://www.indiamart.com/hydromans/
- D.M. Engineering, power packs: https://www.tradeindia.com/d-m-engineering-8393825/product-services.html
- Hydrosun Technology, power packs and cylinders (city not checked): https://www.hydrosuntechnology.in/

## No exact product found: ask for this
- Gear pump: about 16 cc/rev, Group 2 or SAE A mount, 180 bar continuous, at 1,620 rpm (540 x 3) for 25 L/min at 95% volumetric efficiency. Shaft input about 8.8 kW.
- Valve bank: 12 V DC, 25 L/min, 210 bar, manual override on every section, open centre or unloader so the pump idles at low pressure, relief set at 180 bar.
- Holding valves: pilot operated check bolted directly to each leg cylinder; counterbalance (load holding) valve bolted directly to the lift and telescope cylinders. Not remote by hose.
- 60 litre reservoir: baffle, filler breather, level gauge, suction strainer, return filter.
- Hand pump: double selector type, 180 bar, teed into the lift and leg circuits.
- Hoses: two wire braided, working pressure at least 210 bar, burst four times working pressure.
- Wire rope and sheaves: rope maker's certificate; sheave size by the rope maker's bend ratio.

## Size differences to pass to the design
- Load pin: allow 35 mm bore (LB 214) in each leg, not 20 or 25 mm.
- Cylinders: made to order, so ask for closed length, rod diameter and mass on a drawing before cutting brackets.
- PTO pump gearbox: the reference box is rated 124 bar at 40 L/min. 25 L/min at 180 bar is 7.5 kW hydraulic, under its 10 kW, but the seller must confirm the pressure.

# Update: gaps closed in a second pass (12 more web calls)
| Part | Source | What the page states | Status and fit | URL |
|---|---|---|---|---|
| Gear pump | Khare Engineering and Tools (Hydrostar), 75/76 G.M. Industrial Estate, Miraj 416410, Maharashtra. PDF file name says Dowty, title "P8000 series" | Group 1P model 8052: 15.73 cc/rev, 210 bar continuous, 600 to 3,500 rpm, X 56.2 mm, Y 114.4 mm, SAE A 2 bolt or 4 bolt flange, 3/4 inch BSP ports. Next size 8060: 18.2 cc/rev, 210 bar | Confirmed on page; mass to confirm. 8052 gives about 24.1 L/min at 1,620 rpm and 95% efficiency (my calculation), near the 25 asked | http://5.imimg.com/data5/SELLER/Doc/2025/8/535175477/ZQ/BQ/LJ/57479703/dowty-gear-pump.pdf |
| Relief with unloading | Polyhydron, 78-80 Machhe Industrial Estate, Belgaum 590014 | PPRU 10: 100 L/min, 315 bar, optional solenoid unloading, about 2.4 kg threaded or 4.8 kg sub plate | Confirmed on page (mass is a best reading of a garbled table) | https://www.polyhydron.com/pdf/p03600.pdf |
| Wire rope | Usha Martin 6x36 IWRC | Minimum breaking force at 1770 grade, units read as kN: 8 mm 41, 10 mm 63, 12 mm 90. Mass 0.268, 0.418, 0.602 kg/m | Confirmed on the maker's European site. Indian stock and sheave ratio to confirm | https://www.ushamartineurope.com/en/constructions/6x36-iwrc-steel-wire-rope/ |
| Hand pump | Polyhydron HP12, HP16, HP5012, HP5016, and HP5012-ST / HP5016-ST with steel tank | Model names only, on a dealer's list | Model exists on list; ratings to confirm | https://hydroow.com/brand-catalog-polyhydron.html |
| Pilot operated check | Polyhydron CI06, CI10, 2CI (double), CIM06/CIM10 (modular) | Model names only | Ratings to confirm | Same |
| Counterbalance (load holding) | Polyhydron CBS10T, CBS20T | Model names only | Ratings to confirm | Same |

## Local dealers and fabricators, Coimbatore
- Teutonic Hydraulics Pvt Ltd, 19C/1-17 Lucky Plaza Complex, Sanganur Road, Ganapathy Pudur, Coimbatore 641006. Page lists cylinders, mobile, sectional and monoblock valves, pumps, compact and custom power packs, manifolds, hoses, strainers, filler breathers, level gauges. NO ratings published. Best single local enquiry. https://teutonichydraulics.com/
- D.M. Engineering, SF No. 837/B-1/A, Door 28-I, North Garden Street, Therkuppalayam, Coimbatore 641020. Mostly presses; no useful ratings. https://www.tradeindia.com/d-m-engineering-8393825/product-services.html
- Hydromans: page redirected, not read.

## Do not use
- Polyhydron DES 10 (p06631): it is for single acting press cylinders, 10.5 kg, not a mobile 12 V bank.

## Valve bank option
- Polyhydron DE 06, CETOP 03 (ISO 4401-03) solenoid valve: 63 L/min, 315 bar, DC wet pin solenoids. Confirmed on page: https://polyhydron.com/pplproduct/3_directional_controls/c-directionalcontrolvalves.htm (data sheet, not opened: https://polyhydron.com/pdf/p09321.pdf)
- 12 V DC and manual override are NOT stated for DE 06. Ask for both in writing. Larger DE 10 (120 L/min, 315 bar) does state an override, but is oversized and its voltage is not stated.
- Use one DE 06 per function on a shared manifold (Teutonic lists manifolds), with PPRU 10 for relief and unloading.

## Still not found
- A power pack or bare 60 litre reservoir with published dimensions: have the workshop fabricate the tank, with bought strainer, filler breather, level gauge and return filter.
- Hoses with a rating table: Teutonic lists hoses, no ratings. Ask for two wire braid, 210 bar working or more, with a test certificate.
- Sheaves: no page found. Ask the rope maker for the minimum sheave diameter and have them machined to suit.
- PTO gearbox for the pump, Indian maker: still open.
