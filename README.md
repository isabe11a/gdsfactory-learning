# GDSFactory learning

Small photonic integrated-circuit layout exercises using GDSFactory and its
freely available generic demonstration PDK.

## Week 01: two straight waveguides

`week01/layout.py` builds the top cell `week01_straights` with two straight
waveguide instances. Dimensions are in micrometres:

| Instance | Length | Width | Centreline y |
| --- | ---: | ---: | ---: |
| Lower | 100 | 0.5 | 0 |
| Upper | 100 | 0.8 | 10 |

The script activates the generic PDK, creates the straight components, places
references in the top cell, and writes `week01.gds` in the working directory.
The `Component` is a cell definition; `add_ref` creates an instance in its
parent cell, and `movey` changes that instance's placement.

Milestone on 2026-10-14: the author ran this script locally and confirmed that
both waveguides were visible in the exported GDS opened in KLayout. These
nominal dimensions come from the script; dimensional measurement in KLayout
has not yet been reported.

## Week 02: connect a straight to a bend

`week02/layout.py` builds `week02_straight_bend`: an 80 µm straight connected
to a 90° Euler bend with a 10 µm radius parameter. The waveguide width is
0.5 µm. `connect` aligns the bend's input port with the straight's output
port; the two free ends become ports on the parent cell.

## Week 03: reuse a parameterized cell

`week03/layout.py` defines an `@gf.cell` function named `elbow`. Each elbow
contains a straight and the same 90° Euler bend used in Week 02. The top cell,
`week03_cells`, places these instances (dimensions in micrometres):

| Instance | Straight length | Width | Placement y |
| --- | ---: | ---: | ---: |
| Lower | 50 | 0.5 | 0 |
| Middle | 50 | 0.5 | 30 |
| Upper | 100 | 0.5 | 60 |

The lower and middle instances share the same cell definition. Changing the
length creates a separate cell definition for the upper instance.

Milestone on 2026-11-02: Weeks 02 and 03 completed, with Python source and GDS
exports included. Both scripts passed a Python syntax check, and the supplied
GDS files were read to check straight dimensions, bend placement, and instance
reuse. The scripts were not rerun in GDSFactory during upload.

## Week 04: route between offset waveguides

`week04/layout.py` places two 30 µm straight waveguides, with the second
starting at (150, 90) µm. `route_single` joins their facing ports with a
0.5 µm wide route and a 10 µm bend-radius parameter. The two free ends are
exposed as parent ports. The top cell is `week04_route`.

## Week 05: route around a keep-out marker

`week05/layout.py` uses explicit waypoints to route around a rectangular
reference marker on layer (99, 0). The marker spans x = 80–140 µm and
y = −20–40 µm. The upper routing corridor has its centreline at y = 61 µm.
The waveguide is on layer (1, 0), and the top cell is `week05_keepout`.
The marker is visual reference geometry; the route follows the supplied
waypoints rather than automatically avoiding that layer.

## Week 06: check the keep-out margin

`week06/layout.py` adds a geometric check to the Week 05 layout. It converts
20 µm to integer database units, expands the keep-out region, and checks for
overlap with the waveguide. A violation raises an error before writing the
GDS. The accepted route has 20.75 µm minimum clearance from the marker.
This exercise retains the top-cell name `week05_keepout`.

## Week 07: verify exported geometry

`week07/layout.py` exports the three-elbow layout from Week 03 as
`week07.gds`, then reads it into a separate KLayout layout. It checks the
database units, locates the original top cell `week03_cells`, and compares
the recursive geometry on waveguide layer (1, 0) using XOR. An empty XOR
means that the exported waveguide geometry matches the source.

For the deliberate failure test, temporarily uncomment
`after = after.sized(1)`. This enlarges the imported comparison region by one
database unit and should raise `FAIL: waveguide geometry differs.` Leave
that line commented out for normal runs.

### Review on 2026-12-01

All seven scripts were run in separate Python processes using Python 3.12
and the supplied requirements snapshot: GDSFactory 9.51.0, KFactory 3.0.4,
and KLayout 0.30.12. The full snapshot installed successfully on Linux, and
`pip check` reported no broken requirements.

The review verified straight dimensions and placement, the connected
straight/bend and routed paths, exposed port positions and orientations,
and reuse of the two equal-length elbow instances. Independently reading
each generated GDS and comparing every nonempty geometry layer by XOR
passed. The existing Week 02 and Week 03 GDS files also matched the
regenerated geometry.

Both deliberate failure checks worked: lowering the Week 06 corridor to
y = 59 µm triggered the keep-out error before export, and enlarging the
Week 07 comparison region by one database unit triggered the XOR error.
The only change to the uploaded assignment code was restoring the comment
on that Week 07 test line.

## Run on macOS

If the existing environment is already working, keep using it. To set up a
fresh checkout, install [uv](https://docs.astral.sh/uv/getting-started/installation/)
first, then run these commands from the repository root:

```bash
cd week01
uv venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python layout.py
```

Using the explicit interpreter path installs packages into the same environment
that runs the script. Open the resulting `week01.gds` in KLayout using
**File → Open**.

`requirements.txt` is the supplied package snapshot from the first working
macOS environment, including `gdsfactory==9.51.0`. It has not been verified on
platforms other than the original macOS setup and the Linux review above.
The Python `klayout` package listed there and the standalone
KLayout desktop application are separate installations.

To run Weeks 02 and 03 with the environment created above, start from the
repository root:

```bash
cd week02
../week01/.venv/bin/python layout.py
cd ../week03
../week01/.venv/bin/python layout.py
```

Each script writes its GDS to the current directory. Open `week02.gds` or
`week03.gds` in KLayout and select the corresponding design cell,
`week02_straight_bend` or `week03_cells`.

Weeks 04–07 use the same pattern. For example, from the repository root:

```bash
cd week04
../week01/.venv/bin/python layout.py
```

Run each week's script as a separate process. Weeks 06 and 07 intentionally
retain earlier exercises' top-cell names, while writing their own GDS files.

## Files

- `week01/layout.py`: source for the layout.
- `week01/requirements.txt`: captured package versions.
- `week02/layout.py` and `week02/week02.gds`: connected straight and bend.
- `week03/layout.py` and `week03/week03.gds`: three reusable elbow instances.
- `week04/layout.py` and `week04/week04.gds`: routing between offset waveguides.
- `week05/layout.py` and `week05/week05.gds`: waypoint routing around a marker.
- `week06/layout.py` and `week06/week06.gds`: checked 20 µm keep-out margin.
- `week07/layout.py` and `week07/week07.gds`: exported waveguide geometry check.
- `.gitignore`: excludes virtual environments, Python caches, and Finder metadata.

The Week 01 GDS is not included; regenerate it with its script. Weeks 02 and
03 include the author's GDS exports alongside the source. Weeks 04–07 include
GDS files generated from the reviewed scripts.

## Official references

- [GDSFactory geometry tutorial](https://gdsfactory.github.io/gdsfactory/notebooks/00_geometry/)
- [uv Python environments](https://docs.astral.sh/uv/pip/environments/)
- [KLayout downloads](https://www.klayout.de/build.html)

