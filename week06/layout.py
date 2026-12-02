import gdsfactory as gf

gf.gpdk.PDK.activate()
top = gf.Component("week05_keepout")
route_y = 61  # Height of the upper routing corridor, in um.

straight = gf.components.straight(
    length=30, width=0.5, cross_section="strip"
)
left = top.add_ref(straight)
right = top.add_ref(straight)
right.movex(200)

# Visual keep-out marker on a separate reference layer.
top.add_polygon(
    [(80, -20), (140, -20), (140, 40), (80, 40)],
    layer=(99, 0),
)

gf.routing.route_single(
    top,
    port1=left.ports["o2"],
    port2=right.ports["o1"],
    cross_section="strip",
    route_width=0.5,
    bend="bend_euler",
    radius=10,
    steps=[
        {"x": 50},
        {"y": route_y},
        {"x": 180},
        {"y": 0},
    ],
)

top.add_port("o1", port=left.ports["o1"])
top.add_port("o2", port=right.ports["o2"])

waveguide = top.get_region(layer=(1, 0))
keepout = top.get_region(layer=(99, 0))

if waveguide.is_empty() or keepout.is_empty():
    raise ValueError("Check needs both waveguide and keep-out geometry.")

# Convert 20 micrometres to integer database units.
margin = top.kcl.to_dbu(20.0)
guard_region = keepout.sized(margin)
violations = waveguide & guard_region

if not violations.is_empty():
    raise ValueError("FAIL: waveguide enters the 20 um keep-out margin.")

top.write_gds("week06.gds")
print("PASS: keep-out check passed; wrote week06.gds")