"""Render the evidence figures from the computed frontier and sensitivity grid."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

TEAL = "#087866"
NAVY = "#264360"
AMBER = "#a34d12"
GRAY = "#687988"
INK = "#172c3c"
GRID = "#e2e8ed"


def save(fig, path):
    fig.savefig(path, dpi=200, facecolor="white", metadata={"Software": f"Matplotlib {matplotlib.__version__}"})
    plt.close(fig)


def render(directory, moments, w_mvp, risk_free, annual_rate, portfolios, frontier, sensitivity):
    directory.mkdir(parents=True, exist_ok=True)
    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.labelcolor": INK,
        "xtick.color": INK, "ytick.color": INK, "text.color": INK,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#aab9c4", "grid.color": GRID, "grid.linewidth": 0.7,
        "axes.axisbelow": True,
    }):
        fig, ax = plt.subplots(figsize=(8.6, 5.1), layout="constrained")
        ax.grid()
        ax.set_title("The two-stock frontier and its cash allocation line", loc="left",
                     fontsize=14, weight="bold", pad=12)

        higher_mean_direction = 1 if moments.mean_jci > moments.mean_jnj else -1
        for efficient, style, color, label in (
            (False, "--", GRAY, "Dominated risky allocations"),
            (True, "-", TEAL, "Efficient risky allocations"),
        ):
            direction = 1 if efficient else -1
            branch = [row for row in frontier
                      if direction * higher_mean_direction * (row["weight_jci"] - w_mvp) >= 0]
            if moments.mean_jci == moments.mean_jnj:
                branch = [row for row in frontier if row["weight_jci"] == w_mvp] if efficient else frontier
            ax.plot([row["monthly_volatility"] for row in branch],
                    [row["monthly_return"] for row in branch], style, color=color,
                    linewidth=2.3, label=label)

        tangent = portfolios[2]
        vol = tangent["monthly_volatility"]
        mean = tangent["monthly_return"]
        ax.plot([0, vol], [risk_free, mean], color=NAVY, linewidth=2,
                label="Tangency + cash, 0–100% risky")
        ax.plot([vol, 1.4 * vol], [mean, risk_free + 1.4 * (mean - risk_free)],
                ":", color=NAVY, linewidth=2.2, label="Borrowing, 100–140% risky")

        marks = {
            "JNJ": ("o", (-13, -16)), "Minimum variance": ("s", (-120, -5)),
            "Tangency": ("D", (22, -20)), "Equal weight": ("^", (11, -6)),
            "JCI": ("o", (8, 4)),
        }
        for row in portfolios:
            name = row["portfolio"]
            marker, offset = marks[name]
            x, y = row["monthly_volatility"], row["monthly_return"]
            ax.scatter(x, y, color=AMBER if name == "Tangency" else NAVY, marker=marker,
                       edgecolor="white", linewidth=0.7, s=60, zorder=3)
            ax.annotate(name, (x, y), xytext=offset, textcoords="offset points", fontsize=9,
                        arrowprops={"arrowstyle": "-", "color": GRAY, "shrinkA": 2, "shrinkB": 5}
                        if name in ("Minimum variance", "Tangency") else None)

        ax.scatter(0, risk_free, color=NAVY, s=27, zorder=3)
        ax.annotate("Cash proxy", (0, risk_free), xytext=(7, -10), textcoords="offset points", fontsize=9)
        x_max = max(1.4 * vol, *(row["monthly_volatility"] for row in portfolios))
        y_values = [risk_free, risk_free + 1.4 * (mean - risk_free),
                    *(row["monthly_return"] for row in portfolios)]
        y_padding = 0.09 * (max(y_values) - min(y_values))
        ax.set(xlabel="Monthly volatility", ylabel="Mean monthly return",
               xlim=(-0.023 * x_max, 1.11 * x_max),
               ylim=(min(y_values) - y_padding, max(y_values) + y_padding))
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=2))
        ax.legend(loc="upper left", frameon=False, fontsize=8.5)
        save(fig, directory / "frontier.png")

        fig, axes = plt.subplots(1, 3, figsize=(11.2, 4.3), sharey=True, layout="constrained")
        fig.suptitle("Sensitivity of the JCI allocation", x=0.05, ha="left",
                     fontsize=15, weight="bold")
        scenarios = (
            ("annual_cash_yield", "Annual cash yield", annual_rate, True),
            ("equity_correlation", "Equity correlation", moments.correlation, False),
            ("monthly_mean_spread", "Monthly mean spread (JCI − JNJ)",
             moments.mean_jci - moments.mean_jnj, True),
        )
        for axis, (scenario, title, anchor, is_percentage) in zip(axes, scenarios):
            rows = [row for row in sensitivity if row["scenario"] == scenario]
            x = [row["input_value"] for row in rows]
            axis.plot(x, [row["tangency_jci_weight"] for row in rows],
                      linewidth=2.25, color=TEAL, label="Maximum Sharpe")
            axis.plot(x, [row["minimum_variance_jci_weight"] for row in rows],
                      "--", linewidth=1.8, color=NAVY, label="Minimum variance")
            axis.axvline(anchor, color=AMBER, linestyle=":", linewidth=1.7, label="Baseline input")
            axis.set(xlabel=title, ylim=(-0.045, 1.045), yticks=[0, 0.25, 0.5, 0.75, 1])
            axis.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
            if is_percentage:
                axis.xaxis.set_major_formatter(PercentFormatter(1, decimals=1))
            axis.grid()
        axes[0].set_ylabel("JCI weight in risky sleeve")
        axes[0].legend(loc="upper left", frameon=False, fontsize=8)
        save(fig, directory / "sensitivity.png")


def plot_regret(directory, rows):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5))
    fig.subplots_adjust(left=.08, right=.97, top=.72, bottom=.22, wspace=.27)
    fig.text(.08, .91, "How much does a misspecified return spread cost?", color=INK,
             fontsize=17, weight="bold")
    fig.text(.08, .83, "Fixed JCI–JNJ allocations   /   Monthly Sharpe loss relative to the best mix for each spread",
             color=NAVY, fontsize=11)
    for label, color, line in (("Equal", AMBER, ":"), ("Baseline", NAVY, "--"), ("Minimax", TEAL, "-")):
        series = [r for r in rows if r["strategy"] == label]
        x = [r["radius_se"] for r in series]
        for ax, field in ((a, "weight_jci"), (b, "worst_regret")):
            ax.plot(x, [r[field] for r in series], label=label, color=color, ls=line, lw=2.4)
    a.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    for ax, title in ((a, "A    Share invested in JCI"), (b, "B    Worst-case Sharpe loss")):
        ax.set_title(title, loc="left", weight="bold", color=INK, pad=12)
        ax.grid(axis="y", color=GRID)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6, colors=NAVY)
        ax.set_xlim(0, 2)
        ax.set_xticks([0, .5, 1, 1.5, 2])
        ax.axvline(1, color=GRAY, lw=.8, ls=":")
        ax.set_xlabel("Spread error bound (standard errors)", color=NAVY, labelpad=8)
    b.set_ylim(bottom=0)
    fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False)
    save(fig, directory / "regret.png")
