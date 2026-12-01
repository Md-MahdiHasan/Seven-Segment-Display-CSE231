<div align="center">

<img src="assets/banner/header.svg" alt="Seven Segment Display animated banner" width="100%"/>

<a href="#-objective"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=24&duration=2600&pause=700&color=00E5FF&center=true&vCenter=true&width=760&height=50&lines=%F0%9F%94%A2+Displaying+%22032DL-21D31DS1%22+on+a+7-segment;%F0%9F%94%80+Combinational+design+with+74151+multiplexers;%E2%8F%B1%EF%B8%8F+Sequential+MOD-14+counter+with+JK+flip-flops;%F0%9F%94%8C+Clocked+by+an+NE555+astable+timer;%F0%9F%A7%AA+Simulated+in+Logisim+%2B+built+on+breadboards" alt="Typing SVG"/></a>

<p>
  <img src="https://img.shields.io/badge/Logisim-2.7.1-00C853?style=for-the-badge&logo=circuitverse&logoColor=white" alt="Logisim 2.7.1"/>
  <img src="https://img.shields.io/badge/Digital%20Logic-Design-FF6D00?style=for-the-badge&logo=probot&logoColor=white" alt="Digital Logic Design"/>
  <img src="https://img.shields.io/badge/Hardware-Breadboard-F50057?style=for-the-badge&logo=arduino&logoColor=white" alt="Breadboard"/>
  <img src="https://img.shields.io/badge/Clock-NE555-AA00FF?style=for-the-badge&logo=clockify&logoColor=white" alt="NE555"/>
</p>
<p>
  <img src="https://img.shields.io/badge/74151-8%3A1%20MUX%20%C3%977-2979FF?style=flat-square&labelColor=0b0f1a" alt="74151"/>
  <img src="https://img.shields.io/badge/74107-JK%20Flip--Flop%20%C3%972-00B8D4?style=flat-square&labelColor=0b0f1a" alt="74107"/>
  <img src="https://img.shields.io/badge/7411-3--input%20AND-00E676?style=flat-square&labelColor=0b0f1a" alt="7411"/>
  <img src="https://img.shields.io/badge/Counter-MOD--14-FFD600?style=flat-square&labelColor=0b0f1a" alt="MOD-14"/>
  <img src="https://img.shields.io/badge/Course-CSE231L-FF1744?style=flat-square&labelColor=0b0f1a" alt="CSE231L"/>
  <img src="https://img.shields.io/badge/License-Apache%202.0-651FFF?style=flat-square&labelColor=0b0f1a" alt="License"/>
  <img src="https://img.shields.io/github/repo-size/Md-MahdiHasan/Seven-Segment-Display-CSE231?style=flat-square&color=FF4081&labelColor=0b0f1a" alt="Repo size"/>
</p>

<table>
<tr>
<td align="center" width="300">
<img src="assets/images/demo.gif" alt="Hardware demo" width="250"/>
</td>
<td>

### 🎬 Live on the breadboard

The finished hardware cycling through **`032DL-21D31DS1`** on a common-cathode seven-segment display.

| | |
|:--|:--|
| 🔤 **Characters** | 14 |
| 🧠 **Core logic** | 7 × 8:1 MUX |
| 🔁 **Counter** | MOD-14 JK |
| ⏱️ **Clock** | NE555 astable |
| 💰 **Cost** | ≈ Tk. 1,266 |

▶️ [**Watch the full video**](assets/video/hardware-demo.mp4)

</td>
</tr>
</table>

</div>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 📑 Table of Contents

- [🎯 Objective](#-objective)
- [🧩 How It Works](#-how-it-works)
- [📊 Truth Table](#-truth-table)
- [⚡ Phase 1 — Combinational Circuit](#-phase-1--combinational-circuit)
- [⏱️ Phase 2 — Sequential Circuit](#️-phase-2--sequential-circuit)
- [🔌 555 Timer Pulse Generator](#-555-timer-pulse-generator)
- [🛒 Components & Budget](#-components--budget)
- [🚀 Run It in Logisim](#-run-it-in-logisim)
- [📂 Repository Structure](#-repository-structure)
- [🎥 Demo Video](#-demo-video)
- [💡 Discussion & Lessons Learned](#-discussion--lessons-learned)
- [👥 Team](#-team)
- [📜 License](#-license)

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🎯 Objective

> Sequentially display **`032DL-21D31DS1`** on a seven-segment display.

The project shows our skills in digital logic design. We first built the display logic as a **combinational circuit** (and picked the **multiplexer** design as the most efficient one), then made it run on its own as a **sequential circuit** using **JK flip-flops** clocked by an **IC 555 timer**. Each design was simulated in **Logisim** and the final version was built on real breadboards.

<div align="center">
<img src="assets/banner/sequence.svg" alt="The 14-character sequence 032DL-21D31DS1 in seven-segment form" width="100%"/>
</div>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🧩 How It Works

```mermaid
flowchart LR
    A["⏱️ NE555<br/>Astable Clock"]:::clk --> B["🔁 MOD-14 Counter<br/>74107 JK Flip-Flops"]:::cnt
    B -- "A B C D<br/>(0000 → 1101)" --> C["🔀 7 × 74151<br/>8:1 Multiplexers"]:::mux
    B -. "count = 14 → clear" .-> R["🧮 7411 AND<br/>Reset Logic"]:::rst
    R -.-> B
    C -- "a b c d e f g" --> D["🔢 7-Segment<br/>Display (CC)"]:::disp

    classDef clk fill:#8e44ad,color:#fff,stroke:#5e2d73
    classDef cnt fill:#00acc1,color:#fff,stroke:#00707d
    classDef mux fill:#1e88e5,color:#fff,stroke:#0d47a1
    classDef rst fill:#43a047,color:#fff,stroke:#1b5e20
    classDef disp fill:#e53935,color:#fff,stroke:#8e0000
```

1. The **555 timer** produces a steady square-wave clock.
2. A **MOD-14 asynchronous counter** built from JK flip-flops counts `0 → 13` and resets at 14.
3. The 4-bit count `ABCD` drives **seven 8:1 multiplexers** (one for each segment `a`–`g`). `A B C` go to the select lines and `D` / `D'` / `0` / `1` go to the data inputs.
4. The multiplexer outputs light up the right segments for each character.

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 📊 Truth Table

> 🟢 segment ON · ⚫ segment OFF · ❔ don't care

<div align="center">
<img src="assets/banner/segment-map.svg" alt="Segment labels a to g" width="170"/>
</div>

| # | Char | A | B | C | D | a | b | c | d | e | f | g |
|:-:|:----:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | **0** | `0` | `0` | `0` | `0` | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ |
| 1 | **3** | `0` | `0` | `0` | `1` | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ | ⚫ | 🟢 |
| 2 | **2** | `0` | `0` | `1` | `0` | 🟢 | 🟢 | ⚫ | 🟢 | 🟢 | ⚫ | 🟢 |
| 3 | **D** | `0` | `0` | `1` | `1` | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ |
| 4 | **L** | `0` | `1` | `0` | `0` | ⚫ | ⚫ | ⚫ | 🟢 | 🟢 | 🟢 | ⚫ |
| 5 | **-** | `0` | `1` | `0` | `1` | ⚫ | ⚫ | ⚫ | ⚫ | ⚫ | ⚫ | 🟢 |
| 6 | **2** | `0` | `1` | `1` | `0` | 🟢 | 🟢 | ⚫ | 🟢 | 🟢 | ⚫ | 🟢 |
| 7 | **1** | `0` | `1` | `1` | `1` | ⚫ | 🟢 | 🟢 | ⚫ | ⚫ | ⚫ | ⚫ |
| 8 | **D** | `1` | `0` | `0` | `0` | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ |
| 9 | **3** | `1` | `0` | `0` | `1` | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ | ⚫ | 🟢 |
| 10 | **1** | `1` | `0` | `1` | `0` | ⚫ | 🟢 | 🟢 | ⚫ | ⚫ | ⚫ | ⚫ |
| 11 | **D** | `1` | `0` | `1` | `1` | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | ⚫ |
| 12 | **S** | `1` | `1` | `0` | `0` | 🟢 | ⚫ | 🟢 | 🟢 | ⚫ | 🟢 | 🟢 |
| 13 | **1** | `1` | `1` | `0` | `1` | ⚫ | 🟢 | 🟢 | ⚫ | ⚫ | ⚫ | ⚫ |
| 14 | — | `1` | `1` | `1` | `0` | ❔ | ❔ | ❔ | ❔ | ❔ | ❔ | ❔ |
| 15 | — | `1` | `1` | `1` | `1` | ❔ | ❔ | ❔ | ❔ | ❔ | ❔ | ❔ |

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## ⚡ Phase 1 — Combinational Circuit

We built and compared **seven** combinational designs in Logisim:

| 🔧 Method | 📝 Notes |
|---|---|
| 1st canonical form (SOP) | Full minterm expansion for every segment |
| 2nd canonical form (POS) | Full maxterm expansion for every segment |
| K-Map + SOP → **NAND-only** | Simplified with Karnaugh maps |
| K-Map + POS → **NOR-only** | Simplified with Karnaugh maps |
| **Decoder** | 4-to-16 decoder + OR gates |
| **Multiplexer** ⭐ | 8:1 MUX per segment, **chosen as the optimized design** |

<details>
<summary><b>🧮 Simplified K-Map (SOP) equations</b></summary>

```text
a = A'B' + A'CD' + AC'D' + B'D
b = C + AD + B'
c = A + CD + B'C'
d = C'D' + A'B' + A'D' + B'D
e = A'B' + B'C'D' + B'CD
f = C'D' + B'CD
g = A'C'D + A'CD' + ABD' + B'C'D
```
</details>

<details>
<summary><b>🔀 Multiplexer data inputs (select = A B C)</b></summary>

| Seg | I₀ | I₁ | I₂ | I₃ | I₄ | I₅ | I₆ | I₇ |
|:---:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| a | 1 | 1 | 0 | D' | 1 | D | D' | X |
| b | 1 | 1 | 0 | 1 | 1 | 1 | D | X |
| c | 1 | D | 0 | D | 1 | 1 | 1 | X |
| d | 1 | 1 | D' | D' | 1 | D | D' | X |
| e | D' | 1 | D' | D' | D' | D | 0 | X |
| f | D' | D | D' | 0 | D' | D | D' | X |
| g | D | D' | D | D' | D | 0 | D' | X |

</details>

**Why the multiplexer?** It needs fewer ICs, simpler wiring and less overall circuit complexity, which makes it the most cost-effective choice for driving the display.

<div align="center">
<table>
<tr>
<td align="center"><b>🔀 Multiplexer</b><br/><img src="assets/images/multiplexer.png" width="380"/></td>
<td align="center"><b>🧭 Decoder</b><br/><img src="assets/images/decoder.png" width="380"/></td>
</tr>
<tr>
<td align="center"><b>🟢 K-Map (SOP)</b><br/><img src="assets/images/kmap.png" width="380"/></td>
<td align="center"><b>🔵 NAND</b><br/><img src="assets/images/nand.png" width="380"/></td>
</tr>
<tr>
<td align="center"><b>🟣 NOR</b><br/><img src="assets/images/nor.png" width="380"/></td>
<td align="center"><b>📐 1st Canonical (SOP)</b><br/><img src="assets/images/sop.png" width="380"/></td>
</tr>
<tr>
<td align="center" colspan="2"><b>📏 2nd Canonical (POS)</b><br/><img src="assets/images/pos.png" width="380"/></td>
</tr>
</table>
</div>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## ⏱️ Phase 2 — Sequential Circuit

The combinational inputs `A B C D` are replaced by the outputs of a **MOD-14 asynchronous counter** (`QD QC QB QA`), so the display steps through all 14 characters on its own.

We built the counter three ways: with **D**, **JK** ⭐ and **T** flip-flops. The JK version (IC **74107**) is the one used in hardware.

> ℹ️ In Logisim the flip-flops clear when `clear = 1`, so the reset logic uses **AND** gates. On real ICs, clear is active-low (`clear = 0`), so **NAND** gates are normally used instead.

<div align="center">
<table>
<tr>
<td align="center"><b>⭐ JK Flip-Flop</b><br/><img src="assets/images/jk-flipflop.png" width="270"/></td>
<td align="center"><b>D Flip-Flop</b><br/><img src="assets/images/d-flipflop.png" width="270"/></td>
<td align="center"><b>T Flip-Flop</b><br/><img src="assets/images/t-flipflop.png" width="270"/></td>
</tr>
</table>
</div>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🔌 555 Timer Pulse Generator

The **NE555** runs in **astable mode** as a free-running oscillator. An external RC network (two resistors and a capacitor) sets the frequency, and the 100 kΩ potentiometer makes the display speed adjustable.

<div align="center">
<img src="assets/images/555-timer-circuit.png" width="420" alt="555 timer astable circuit"/>
</div>

**Parts:** IC-555 · 220 Ω & 10 kΩ resistors · 100 kΩ potentiometer · 10 µF & 10 nF (ceramic) capacitors · LED · 9 V battery + clip · breadboard · jumper wires

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🛒 Components & Budget

| 🧩 Component | Qty |
|---|:-:|
| IC 74151 (8:1 multiplexer) | 7 |
| IC 74107 (dual JK flip-flop with clear) | 2 |
| IC 7411 (triple 3-input AND) | 1 |
| NE555 timer IC | 1 |
| LM7805 voltage regulator (5 V) | 1 |
| 7-segment display (common cathode) | 1 |
| Breadboard (840 tie points) | 3 |
| 220 Ω resistors | 8 |
| 10 kΩ resistor, 100 kΩ resistor, 100 kΩ potentiometer | 1 each |
| 10 µF & 10 nF capacitors | 1 each |
| LEDs, 9 V battery + connector, jumper wires, crocodile clips | — |

💰 **Total cost: ≈ Tk. 1,266** (Tk. 1,109.48 + Tk. 156.66 incl. shipping). Full details are in the [project report](docs/Project-Report.pdf).

<details>
<summary><b>🧾 View purchase receipts</b></summary>
<br/>
<img src="assets/images/budget-1.png" width="600" alt="Receipt 1"/>
<br/><br/>
<img src="assets/images/budget-2.png" width="600" alt="Receipt 2"/>
</details>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🚀 Run It in Logisim

1. ⬇️ **Install Logisim 2.7.1** from the [official site](http://www.cburch.com/logisim/) ([SourceForge download](https://sourceforge.net/projects/circuit/files/2.7.x/2.7.1/)). It needs [Java](https://www.java.com/download/).
   > 💡 [Logisim-evolution](https://github.com/logisim-evolution/logisim-evolution) can usually open these files too.
2. 📥 **Clone this repo**
   ```bash
   git clone https://github.com/Md-MahdiHasan/Seven-Segment-Display-CSE231.git
   ```
3. 📂 **Open a circuit:** `File → Open` and pick a file from [`circuits/`](circuits/).
   - [`project-sequential-part.circ`](circuits/project-sequential-part.circ): every implementation (SOP, POS, K-Map, NAND, NOR, Decoder, Multiplexer, D/JK/T flip-flop counters).
   - [`Project.circ`](circuits/Project.circ): earlier combinational project and practice circuits.
4. 🗂️ Pick a sub-circuit from the **Explorer** panel on the left (for example `Multiplexer` or `Multiplexer Seq`).
5. ▶️ **Simulate:**
   - Combinational: pick the **Poke tool** (👆) and toggle inputs `A B C D`.
   - Sequential: turn on **Simulate → Ticks Enabled** (`Ctrl + K`) and adjust **Tick Frequency** to watch the sequence play.

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 📂 Repository Structure

```text
Seven-Segment-Display-CSE231/
├── 📁 circuits/
│   ├── Project.circ                    # Combinational project & practice circuits
│   └── project-sequential-part.circ    # All implementations incl. sequential counters
├── 📁 docs/
│   ├── Project-Report.pdf              # Full project report
│   ├── Components-Reference.pdf        # IC reference sheets (74151, 7476, CD4027, ...)
│   └── Display-Sequences-Sec08.pdf     # Assigned display sequence per group
├── 📁 assets/
│   ├── 📁 banner/                      # Custom animated SVG banner, sequence strip & dividers
│   ├── 📁 images/                      # Circuit screenshots & demo GIF
│   └── 📁 video/hardware-demo.mp4      # Breadboard demo video
├── 📁 tools/generate_banners.py      # Python script that draws the SVG artwork
├── LICENSE
└── README.md
```

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 🎥 Demo Video

▶️ **[Watch the full hardware demo (MP4, 45 s)](assets/video/hardware-demo.mp4)**

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 💡 Discussion & Lessons Learned

- ✅ Got a clear, hands-on understanding of how **seven-segment displays**, **combinational circuits** and **sequential circuits** work.
- 🏙️ The same ideas power real displays at airports, bus stations, weighing machines and weather instruments.
- ⚠️ **Challenges:**
  - 🔋 Power supply problems: the 5 V supply sometimes gave a weak output.
  - 🧩 IC complications and differences between the **Logisim simulation and real hardware**, especially in the sequential part.
  - 💸 The budget went up because of gaps in early planning.

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 👥 Team

<div align="center">

**Group 05 · Section 08 · CSE231L, North South University**

| 👤 Member |
|:-:|
| **Md Mahdi Hasan** |
| Tonmoy Biswas |
| Fiad Sarowar |
| Shilvia Islam Lio |
| Puja Ghosh |

🎓 **Faculty:** Dr. Md. Abdur Razzak  ·  📝 **Submitted to:** Jannatul Ferdaous  ·  📅 **Submitted:** 24 Nov 2023

</div>

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

## 📜 License

This project is licensed under the [Apache License 2.0](LICENSE).

<p align="center"><img src="assets/banner/divider.svg" width="100%" alt=""/></p>

<div align="center">

⭐ **If you found this project helpful, consider giving it a star!** ⭐

Made with ❤️ and lots of jumper wires by [Md Mahdi Hasan](https://github.com/Md-MahdiHasan)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:ff1744,25:ffd600,50:00e676,75:00e5ff,100:d500f9&height=120&section=footer" width="100%" alt=""/>
