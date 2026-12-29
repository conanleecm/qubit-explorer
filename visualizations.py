import plotly.graph_objects as go
import math
from quantum import get_bloch_coordinates, are_states_equivalent, get_state_name


def create_complex_plane(amplitude, phase_degrees):

    real = amplitude.real
    imag = amplitude.imag

    fig = go.Figure()

    fig.add_trace(go.Scatter(x=[0, real], y=[0, imag], mode="markers"))

    fig.update_layout(xaxis_title="Real part", yaxis_title="Imaginary part")

    fig.update_xaxes(
        range=[-1, 1],
        constrain="domain",
        zeroline=True,
        zerolinecolor="white",
        zerolinewidth=2,
        dtick=0.5,
        showgrid=True,
        gridcolor="#334155",
        tickfont=dict(size=16, color="#E2E8F0"),
        title_font=dict(size=18),
    )

    fig.update_yaxes(
        range=[-1, 1],
        scaleanchor="x",
        scaleratio=1,
        constrain="domain",
        zeroline=True,
        zerolinecolor="white",
        zerolinewidth=2,
        dtick=0.5,
        showgrid=True,
        gridcolor="#334155",
        tickfont=dict(size=16, color="#E2E8F0"),
        title_font=dict(size=18),
    )

    fig.update_layout(
        font=dict(size=16),
        height=480,
        margin=dict(l=50, r=50, t=20, b=50),
        showlegend=False,
    )

    fig.add_annotation(
        x=real,
        y=imag,
        ax=0,
        ay=0,
        xref="x",
        yref="y",
        axref="x",
        ayref="y",
        text="",
        showarrow=True,
        arrowhead=3,
        arrowcolor="#38BDF8",
        arrowwidth=3,
    )

    radius = abs(amplitude)
    fig.add_shape(
        type="circle",
        x0=-radius,
        y0=-radius,
        x1=radius,
        y1=radius,
        line=dict(color="#94A3B8", width=2, dash="dash"),
    )

    arc_radius = 0.15
    arc_x = []
    arc_y = []

    for angle in range(phase_degrees + 1):
        angle_radians = math.radians(angle)
        arc_x.append(arc_radius * math.cos(angle_radians))
        arc_y.append(arc_radius * math.sin(angle_radians))

    fig.add_trace(
        go.Scatter(x=arc_x, y=arc_y, mode="lines", line=dict(color="#FBBF24", width=3))
    )

    label_angle = math.radians(phase_degrees / 2)
    label_radius = arc_radius + 0.12

    fig.add_annotation(
        x=label_radius * math.cos(label_angle),
        y=label_radius * math.sin(label_angle),
        text=f"{phase_degrees}°",
        showarrow=False,
        font=dict(size=18, color="#FBBF24"),
    )

    return fig


def create_bloch_sphere(state, target_state):

    x, y, z = get_bloch_coordinates(state)
    target_x, target_y, target_z = get_bloch_coordinates(target_state)

    fig = go.Figure()

    state_match = are_states_equivalent(state, target_state)
    current_name = get_state_name(state)
    target_name = get_state_name(target_state)

    if state_match:
        state_label = "Target reached"
        state_color = "#34D399"
    else:
        state_label = "Current state"
        state_color = "#38BDF8"

    if current_name != "Other state":
        state_label = f"{state_label}: {current_name}"

    target_label = "Target state"

    if target_name != "Other state":
        target_label = f"{target_label}: {target_name}"

    fig.add_trace(
        go.Scatter3d(
            x=[0, x],
            y=[0, y],
            z=[0, z],
            mode="lines+markers",
            line=dict(color=state_color, width=6),
            marker=dict(size=[0, 6], color=state_color),
            hoverinfo="skip",
        )
    )
    fig.add_trace(
        go.Scatter3d(
            x=[1.3 * x],
            y=[1.3 * y],
            z=[1.3 * z],
            mode="text",
            text=[state_label],
            textposition="middle center",
            textfont=dict(size=20, color=state_color, weight=600),
            hoverinfo="skip",
        )
    )

    if not state_match:
        fig.add_trace(
            go.Scatter3d(
                x=[0, target_x],
                y=[0, target_y],
                z=[0, target_z],
                mode="lines+markers",
                line=dict(color="#FBBF24", width=6),
                marker=dict(size=[0, 6], color="#FBBF24"),
                hoverinfo="skip",
            )
        )

        fig.add_trace(
            go.Scatter3d(
                x=[1.3 * target_x],
                y=[1.3 * target_y],
                z=[1.3 * target_z],
                mode="text",
                text=[target_label],
                textposition="middle center",
                textfont=dict(size=20, color="#FBBF24", weight=600),
                hoverinfo="skip",
            )
        )

    fig.update_layout(
        scene=dict(
            xaxis=dict(range=[-1.5, 1.5], visible=False),
            yaxis=dict(range=[-1.5, 1.5], visible=False),
            zaxis=dict(range=[-1.5, 1.5], visible=False),
            aspectmode="cube",
            camera=dict(eye=dict(x=0.95, y=0.95, z=0.7)),
        ),
        height=480,
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
    )

    sphere_x = []
    sphere_y = []
    sphere_z = []

    for theta in range(0, 181, 5):
        theta_rad = math.radians(theta)

        row_x = []
        row_y = []
        row_z = []

        for phi in range(0, 361, 5):
            phi_rad = math.radians(phi)
            row_x.append(math.sin(theta_rad) * math.cos(phi_rad))
            row_y.append(math.sin(theta_rad) * math.sin(phi_rad))
            row_z.append(math.cos(theta_rad))

        sphere_x.append(row_x)
        sphere_y.append(row_y)
        sphere_z.append(row_z)

    fig.add_trace(
        go.Surface(
            x=sphere_x,
            y=sphere_y,
            z=sphere_z,
            opacity=0.25,
            showscale=False,
            hoverinfo="skip",
            colorscale=[
                [0, "#334155"],
                [0.25, "#475569"],
                [0.5, "#64748B"],
                [0.75, "#94A3B8"],
                [1, "#CBD5E1"],
            ],
            contours=dict(
                x=dict(highlight=False),
                y=dict(highlight=False),
                z=dict(highlight=False),
            ),
        )
    )

    fig.add_trace(
        go.Scatter3d(
            x=[-1, 1, None, 0, 0, None, 0, 0],
            y=[0, 0, None, -1, 1, None, 0, 0],
            z=[0, 0, None, 0, 0, None, -1, 1],
            mode="lines",
            line=dict(color="#94A3B8", width=3),
            connectgaps=False,
            showlegend=False,
            hoverinfo="skip",
        )
    )

    reference_names = ["|0⟩", "|1⟩", "|+⟩", "|−⟩", "|+i⟩", "|−i⟩"]

    reference_labels = []

    for name in reference_names:
        if name == current_name or name == target_name:
            reference_labels.append("")
        else:
            reference_labels.append(name)

    fig.add_trace(
        go.Scatter3d(
            x=[0, 0, 1.15, -1.15, 0, 0],
            y=[0, 0, 0, 0, 1.15, -1.15],
            z=[1.15, -1.15, 0, 0, 0, 0],
            mode="text",
            text=reference_labels,
            textposition="middle center",
            textfont=dict(size=20),
            hoverinfo="skip",
        )
    )

    circle_cos = []
    circle_sin = []

    for angle in range(0, 361, 5):
        radians = math.radians(angle)
        circle_cos.append(math.cos(radians))
        circle_sin.append(math.sin(radians))

    zeros = [0] * len(circle_cos)

    fig.add_trace(
        go.Scatter3d(
            x=circle_cos,
            y=circle_sin,
            z=zeros,
            mode="lines",
            line=dict(color="#94A3B8", width=2),
            opacity=0.5,
            hoverinfo="skip",
        )
    )
    return fig
