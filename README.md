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
other platforms. The Python `klayout` package listed there and the standalone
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

## Files

- `week01/layout.py`: source for the layout.
- `week01/requirements.txt`: captured package versions.
- `week02/layout.py` and `week02/week02.gds`: connected straight and bend.
- `week03/layout.py` and `week03/week03.gds`: three reusable elbow instances.
- `.gitignore`: excludes virtual environments, Python caches, and Finder metadata.

The Week 01 GDS is not included; regenerate it with its script. Weeks 02 and
03 include the author's GDS exports alongside the source.

## Official references

- [GDSFactory geometry tutorial](https://gdsfactory.github.io/gdsfactory/notebooks/00_geometry/)
- [uv Python environments](https://docs.astral.sh/uv/pip/environments/)
- [KLayout downloads](https://www.klayout.de/build.html)

