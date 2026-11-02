import gdsfactory as gf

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

top.write_gds("week03.gds")
