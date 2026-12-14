import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

fig, ax = plt.subplots(figsize=(12, 8))

fig.patch.set_facecolor("#0F172A")
ax.set_facecolor("#0F172A")

def entity(x, y, w, h, title, fields):
    ax.add_patch(Rectangle(
        (x, y), w, h,
        facecolor="#1E293B",
        edgecolor="#2DD4BF",
        linewidth=2
    ))

    ax.text(
        x + w / 2, y + h - 0.35,
        title, ha="center",
        color="#2DD4BF",
        fontsize=13, weight="bold"
    )

    ax.plot(
        [x, x + w],
        [y + h - 0.6, y + h - 0.6],
        color="#2DD4BF"
    )

    for i, field in enumerate(fields):
        ax.text(
            x + 0.2, y + h - 1 - i * 0.45,
            field, color="white", fontsize=11
        )

entity(0.5, 5, 4, 1.8, "TRANSACTIONS", [
    "PK: transaction_id"
])

entity(7.5, 5, 4, 1.8, "PRODUCTS", [
    "PK: item"
])

entity(3.5, 1.8, 5, 2.2, "BASKET_TRANSACTIONS", [
    "PK, FK: transaction_id",
    "PK, FK: item"
])

ax.plot(
    [2.5, 2.5, 4.5, 4.5],
    [5, 4.5, 4.5, 4],
    color="white", linewidth=1.5
)

ax.plot(
    [9.5, 9.5, 7.5, 7.5],
    [5, 4.5, 4.5, 4],
    color="white", linewidth=1.5
)

ax.text(2.2, 4.75, "1", color="white", fontsize=12)
ax.text(4.7, 4.1, "N", color="white", fontsize=12)
ax.text(9.7, 4.75, "1", color="white", fontsize=12)
ax.text(7.1, 4.1, "N", color="white", fontsize=12)

ax.text(
    6, 7.5, "MARKET BASKET ANALYSIS",
    ha="center", fontsize=22,
    color="#2DD4BF", weight="bold"
)

ax.text(
    6, 7.05, "Conceptual Entity Relationship Diagram",
    ha="center", fontsize=14, color="white"
)

ax.text(
    6, 0.9,
    "Transactions and Products have a many-to-many relationship.",
    ha="center", color="white", fontsize=11
)

ax.text(
    6, 0.4, "Developed by Amish Waqar",
    ha="center", color="#94A3B8", fontsize=10
)

ax.set_xlim(0, 12)
ax.set_ylim(0, 8)
ax.axis("off")

plt.savefig(
    BASE / "reports" / "ER_Diagram.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.close()

print("ER Diagram generated successfully!")