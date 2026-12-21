"""Figures for the load application point tutorial (not part of the exercise itself)."""

import matplotlib.pyplot as plt
import numpy as np


def plot_coordinates(tigl_h, comp_seg_uid, points, section_point=None):
    """
    Explain the coordinates of the load reference points in two plots.

    Left: top view of the wing with the wing segments (grey) and the eta/xsi grid of the
    component segment (blue). The load reference points are drawn as green dots.
    Right: profile section at `section_point` (eta, xsi, relHeight): lower and upper wing
    surface, chord line and the point at relHeight on the normal of the chord surface.

    points: list of (eta, xsi, relHeight, referenceUID) in component segment coordinates
    """
    wing_uid = tigl_h.wingComponentSegmentPointGetSegmentEtaXsi(comp_seg_uid, 0.5, 0.5)[0]
    wing_index = tigl_h.wingGetIndex(wing_uid)
    s = np.linspace(0, 1, 41)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6), gridspec_kw={"width_ratios": [1.4, 1]})

    # top view: y to the right, flight direction (-x) upwards as in the 3D top view
    for seg in range(1, tigl_h.wingGetSegmentCount(wing_index) + 1):
        outline = [(0, x) for x in s] + [(e, 1) for e in s] + [(1, x) for x in s[::-1]] + [(e, 0) for e in s[::-1]]
        xyz = np.array([tigl_h.wingGetChordPoint(wing_index, seg, e, x) for e, x in outline])
        ax1.plot(xyz[:, 1], xyz[:, 0], color="0.55", lw=2.5, zorder=1)
        center = tigl_h.wingGetChordPoint(wing_index, seg, 0.5, 0.85)
        ax1.annotate(f"segment {seg}", (center[1], center[0]), color="0.4", ha="center", fontsize=9)
    for value in np.linspace(0, 1, 6):
        eta_line = np.array([tigl_h.wingComponentSegmentGetPoint(comp_seg_uid, value, x) for x in s])
        xsi_line = np.array([tigl_h.wingComponentSegmentGetPoint(comp_seg_uid, e, value) for e in s])
        ax1.plot(eta_line[:, 1], eta_line[:, 0], color="#1f4e9c", lw=0.8, ls="--")
        ax1.plot(xsi_line[:, 1], xsi_line[:, 0], color="#1f4e9c", lw=0.8, ls="--")
        ax1.annotate(f"η={value:.1f}", (eta_line[-1, 1], eta_line[-1, 0]), color="#1f4e9c",
                     textcoords="offset points", xytext=(0, -10), ha="center", va="top", fontsize=8)
        ax1.annotate(f"ξ={value:.1f}", (xsi_line[0, 1], xsi_line[0, 0]), color="#1f4e9c",
                     textcoords="offset points", xytext=(-4, 0), ha="right", va="center", fontsize=8)
    ref = np.array([tigl_h.wingComponentSegmentGetPoint(uid, eta, xsi) for eta, xsi, _, uid in points])
    ax1.plot(ref[:, 1], ref[:, 0], "-o", color="#1a9850", lw=2, ms=7, zorder=3, label="load reference line")
    ax1.invert_yaxis()
    ax1.set_aspect("equal")
    ax1.set_xlabel("y [m]")
    ax1.set_ylabel("x [m]")
    ax1.set_title("Top view: wing segments (grey) and component segment η/ξ (blue)")
    ax1.legend(loc="upper right")
    ax1.set_xlim(left=ax1.get_xlim()[0] - 1.5)  # room for the ξ labels

    # profile section through the given point
    if section_point is not None:
        eta, xsi, rel_height = section_point
        _, segm_uid, segm_eta, segm_xsi = tigl_h.wingComponentSegmentPointGetSegmentEtaXsi(comp_seg_uid, eta, xsi)[:4]
        segm_index = tigl_h.wingGetSegmentIndex(segm_uid)[0]
        upper = np.array([tigl_h.wingGetUpperPoint(wing_index, segm_index, segm_eta, x) for x in s])
        lower = np.array([tigl_h.wingGetLowerPoint(wing_index, segm_index, segm_eta, x) for x in s])
        chord = np.array([tigl_h.wingGetChordPoint(wing_index, segm_index, segm_eta, x) for x in (0, 1)])
        normal = np.array(tigl_h.wingGetChordNormal(wing_index, segm_index, segm_eta, segm_xsi))
        normal /= np.linalg.norm(normal)
        p_lo = np.array(tigl_h.wingGetLowerPointAtDirection(wing_index, segm_index, segm_eta, segm_xsi, *normal)[:3])
        p_up = np.array(tigl_h.wingGetUpperPointAtDirection(wing_index, segm_index, segm_eta, segm_xsi, *normal)[:3])
        p = p_lo + rel_height * (p_up - p_lo)

        ax2.fill(np.r_[upper[:, 0], lower[::-1, 0]], np.r_[upper[:, 2], lower[::-1, 2]], color="#9fb3c8", alpha=0.4)
        ax2.plot(upper[:, 0], upper[:, 2], color="0.3")
        ax2.plot(lower[:, 0], lower[:, 2], color="0.3")
        ax2.plot(chord[:, 0], chord[:, 2], color="0.55", ls="--", label="chord (relHeight not given)")
        ax2.plot([p_lo[0], p_up[0]], [p_lo[2], p_up[2]], color="#1f4e9c", lw=1.5, label="normal of the chord surface")
        for q, text in ((p_lo, "relHeight = 0"), (p_up, "relHeight = 1")):
            ax2.plot(q[0], q[2], "o", color="#1f4e9c")
            ax2.annotate(text, (q[0], q[2]), textcoords="offset points", xytext=(8, -12 if q is p_lo else 6),
                         color="#1f4e9c", fontsize=9)
        ax2.plot(p[0], p[2], "o", color="#1a9850", ms=9, label=f"relHeight = {rel_height}")
        ax2.set_aspect(3)  # z exaggerated, otherwise the profile is very flat
        ax2.set_xlabel("x [m]")
        ax2.set_ylabel("z [m] (scaled ×3)")
        ax2.set_title(f"Profile section at component segment η={eta}, ξ={xsi}\n"
                      f"= {segm_uid}: segment η={segm_eta:.3f}, ξ={segm_xsi:.3f}")
        ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), fontsize=9)
    else:
        ax2.axis("off")

    fig.tight_layout()
    plt.show()
