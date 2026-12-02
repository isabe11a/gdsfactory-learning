import gdsfactory as gf

gf.gpdk.PDK.activate()
top = gf.Component("week04_route")

straight = gf.components.straight(
    length=30, width=0.5, cross_section="strip"
)
left = top.add_ref(straight)
right = top.add_ref(straight)
right.movex(150)
right.movey(90)  # All dimensions are in micrometres.

gf.routing.route_single(
    top,
    port1=left.ports["o2"],
    port2=right.ports["o1"],
    cross_section="strip",
    route_width=0.5,
    radius=10,
)

top.add_port("o1", port=left.ports["o1"])
top.add_port("o2", port=right.ports["o2"])
top.pprint_ports()
top.write_gds("week04.gds")