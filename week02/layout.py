import gdsfactory as gf

gf.gpdk.PDK.activate()
top = gf.Component("week02_straight_bend")

straight = top.add_ref(
    gf.components.straight(
        length=80, width=0.5, cross_section="strip"
    )
)
bend = top.add_ref(
    gf.components.bend_euler(
        radius=10, angle=90, width=0.5, cross_section="strip"
    )
)

bend.connect("o1", straight.ports["o2"])

# Expose the two unconnected ends on the parent cell.
top.add_port("o1", port=straight.ports["o1"])
top.add_port("o2", port=bend.ports["o2"])

top.pprint_ports()
top.write_gds("week02.gds")
