import gdsfactory as gf
import klayout.db as kdb

gf.gpdk.PDK.activate()

@gf.cell
def elbow(length: float = 50.0) -> gf.Component:
    c = gf.Component()
    straight = c.add_ref(
        gf.components.straight(
            length=length, width=0.5, cross_section="strip"
        )
    )
    bend = c.add_ref(
        gf.components.bend_euler(
            radius=10, angle=90, width=0.5, cross_section="strip"
        )
    )
    bend.connect("o1", straight.ports["o2"])
    c.add_port("o1", port=straight.ports["o1"])
    c.add_port("o2", port=bend.ports["o2"])
    return c

top = gf.Component("week03_cells")
for y, length in [(0, 50), (30, 50), (60, 100)]:
    cell = elbow(length=length)
    instance = top.add_ref(cell)
    instance.movey(y)
    print(f"y={y}, length={length}: {cell.name}")

before = top.get_region(layer=(1, 0))

if before.is_empty():
    raise ValueError("No waveguide geometry to check.")

top.write_gds("week07.gds")

check_layout = kdb.Layout()
check_layout.read("week07.gds")

if check_layout.dbu != top.kcl.dbu:
    raise ValueError("Database units differ.")

loaded_cell = check_layout.cell(top.name)
if loaded_cell is None:
    raise ValueError(f"Cell {top.name!r} not found in week07.gds.")

waveguide_layer = check_layout.find_layer(1, 0)
if waveguide_layer is None:
    raise ValueError("Waveguide layer (1, 0) not found in week07.gds.")

after = kdb.Region(loaded_cell.begin_shapes_rec(waveguide_layer))

# Uncomment temporarily to test that the checker detects a change:
# after = after.sized(1)

difference = before ^ after

if not difference.is_empty():
    raise ValueError("FAIL: waveguide geometry differs.")

print("PASS: exported waveguide geometry matches the source.")
