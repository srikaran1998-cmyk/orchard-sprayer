# Trailer mounted orchard sprayer with a 12 m telescopic mast

Concept design for a trailer mounted air assisted sprayer for tall coconut palms,
towed and driven by a 60 hp tractor through the PTO at 540 rpm.

## Not checked for building

This is an unfinished concept. Nothing here has been built or physically tested.
Every figure in this repository is a computer estimate or a hand calculation, not
a test result. The mast, outriggers and chassis must be checked by a qualified
structural engineer before anything is fabricated.

Known unresolved items are listed in STATUS.md. The assembly steps and cut list
in the CAD tab data are out of date and should not be given to a workshop.

## What it is

- Three stage telescopic mast, 12 m extended, 4.9 m folded. The tube bore carries
  the air, so the structure and the duct are the same metal.
- Stages 4,800 mm, overlaps 1,200 mm, outside diameters 355.6, 323.9 and 273.0 mm.
- Nozzle outlet about 14.5 m above ground. Estimated canopy reach 19 to 21 m.
- 2,000 litre tank, two rear outriggers plus a centre front prop, single axle on
  tractor size tyres, no trailer brakes.
- Slew 180 degrees each way on a worm drive. Head tilt fixed, set by hand on the
  ground with a pin, near 45 degrees.
- Controls: a portable sealed pendant on one cable, switches and relays only, with
  load switches on both legs and the prop and a travel pin switch in the lift
  interlock. The trailer carries its own battery and alternator.

## Estimated figures

| Quantity | Figure |
| --- | --- |
| Empty mass | 5,389 kg |
| Laden mass | 7,389 kg |
| Folded travel height | 2,980 mm |
| Tipping factor, mast extended, 10 m/s wind and 5 degree slope | 3.61 empty, 3.65 laden |
| Foot pressures | 34 to 63 kPa on 700 mm square feet |
| Hitch load, folded | +53 kg empty, +776 kg laden |
| Blower duty | 6,500 m3/h at 1,400 Pa, about 4.2 kW at the shaft |
| Jet velocity at the outlet | about 34 m/s |

## Contents

- `cad/` Partdown source files for the model, including the stress test definitions
- `images/` general view, folded for travel, working sequence, assembly views
- `sourcing/` supplier research for India, with confirmed and unconfirmed parts marked
- `analysis/` the scripts used for the air, drift, tipping and sway calculations
- `STATUS.md` what is done and what is not

## Operating limits marked on the machine

10 m/s wind and 5 degrees of slope at the feet after levelling. The wind limit is
structural. A separate and much lower wind limit for spraying is still to be set,
and needs agronomic advice rather than calculation.
