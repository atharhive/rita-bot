# Accessibility thresholds for a twin that audits buildings

For a scanned indoor twin whose product claim is "this room fails code", the audit is the
demo. Two things make it credible: the numbers come from a published clause, and every
finding is attached to the element that failed in 3D.

## Threshold table

| Check | ADA 2010 | NBC 2016 (India) | Clause note |
|---|---|---|---|
| Door clear width | 0.815 m | 0.900 m | ADA 404.2.3; NBC 3.11.2 |
| Accessible route width | 0.915 m | 1.200 m | ADA 403.5.1; NBC 3.11.3 |
| Level change without a ramp | 0.013 m | 0.013 m | ADA 303.2; NBC 3.11.4 |
| Ramp slope | 1:12 (8.33%) | 1:12 | ADA 405.2; NBC 3.11.5 |
| Turning circle | 1.525 m | 1.500 m | ADA 304.3.1; NBC 3.11.6 |
| Headroom | 2.030 m | 2.100 m | ADA 307.2; NBC 3.11.7 |
| Route from entrance to each POI | required | required | ADA 206.2.1; NBC 3.11.1 |

Treat these as the starting table for the two jurisdictions most likely to be asked
about, not as a substitute for the current published edition. Cite the standard and the
clause in the finding string, and keep the table in one module so a single edit restates
every finding.

## What makes a finding defensible

- **Measure from geometry, never from a form.** Each check reads the mesh: door width from
the two jamb faces, level change from the two floor planes, slope from the ramp triangle
normal, headroom from the ceiling plane above the route. A finding that cannot name the
two points it came from is a guess with a severity colour.
- **Carry `measured`, `required`, `clause`, `severity`, `elementId`, `position`.** The
  position is what lets the viewer drop a pin on the failing doorway; without it the audit
  is a list that could have been typed by hand.
- **Reachability is a finding, not a footnote.** Run the path query on the most
  restrictive profile (0.45 m radius, 0.05 m step, ~4.8 deg slope) from the entrance to
  every POI. A destination the wheelchair graph cannot reach is a critical finding even
  when every individual width passes, because the combination is what blocks the route.
- **A profile switch that changes the answer is the most persuasive single demo beat.**
  Same room, same destination: the visitor route is 10 m, the wheelchair route does not
  exist. That contrast explains erosion, step height and slope limits without a slide.
- **Report the pass rate, not just the failures.** "4 critical, 1 major, 69% pass" is what
  a facilities reader can act on; a wall of red is not.

## Pitfalls

- **Do not invent tolerance.** A synthetic fixture has exact scale, so its viewer should
  say "exact by construction"; a captured twin must show the measured tolerance. Claiming
  a tolerance figure the pipeline never computed is the first thing a reviewer checks.
- **Round only in the label.** Keep metres in the model and format at the last step, or a
  door at 0.8149 m starts passing because of a rounding choice.
- **One scale for every layer.** Splats, shell mesh and audit geometry must be registered
  in the same frame; a 3% mismatch between the splat layer and the collision mesh turns
  every measurement into a coincidence.
