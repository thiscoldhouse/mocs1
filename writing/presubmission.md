---
title: "Mud splatters on cars"
subtitle: "A MOCS1 project draft"
author: "Callie, Ale, Raghav, Sam (team CARS!)"
documentclass: article
classoption:
  - 11pt
linestretch: 1
numbersections: false
toc: false
toc-depth: 2
colorlinks: true

bibliography: refs.bib
figPrefix:
  - "Figure"
  - "Figures"
csl: chicago-author-date.csl
header-includes:
  - \usepackage[T1]{fontenc}
  - \usepackage{microtype}
  - \usepackage{graphicx}
  - \usepackage{xcolor}
  - \usepackage{fancyhdr}
  - \usepackage{titlesec}
  - \usepackage{newtxtext}
  - \definecolor{MidnightBlue}{HTML}{19365C}
  - \pagestyle{fancy}
  - \fancyhf{}
  - \fancyhead[L]{\small\textit{Mud splatters on cars}}
  - \fancyhead[R]{\small\textit{Team CARS}}
  - \fancyfoot[C]{\thepage}
  - \setlength{\headheight}{14pt}
  - \setlength{\columnsep}{0.28in}
  - \titleformat{\section}{\large\bfseries}{\thesection}{0.5em}{}
  - \titleformat{\subsection}{\normalsize\bfseries}{\thesubsection}{0.5em}{}
  - \setlength{\parindent}{0pt}
  - \setlength{\parskip}{6pt}
  - \usepackage{caption}
  - \usepackage{float}
  - \usepackage{booktabs}
  - \usepackage{adjustbox}
  - \usepackage{etoolbox}  
  - \captionsetup[figure]{
      font={small},
      labelfont={bf,sf},
      textfont={small},
      labelsep=period,
      justification=centering,
      singlelinecheck=false,
      skip=6pt
    }
  - \captionsetup[table]{
      font={small},
      labelfont={bf,sf},
      labelsep=period,
      justification=raggedright,
      singlelinecheck=false,
      skip=6pt
    }
---

Our goal is to determine whether and by what mechanism mud "frowns" on
cars --- which are ubiquitous in muddy Vermont --- can be described
using simple mathematical models described in class. An example of these
frowns is provided in Figures 1 and 2, though the pattern (or perhaps
similar patterns) may be visible in other media, such as deposition from
suspended sediment (soy milk) shown in Figure 3.

![Mud splatter pattern on a relatively less dirty car, at least by Ale's standards.](img/mud2.jpg){width=40%}

As all of the theoretical models which we have speculated may be the
cause of the patterns are thus far unsatisfying as mechanisms, our
project will involve a number of potential models which will be
evaluated for their ability to capture the same patterns using simple,
physically plausible mechanisms (gravity, friction, spray force, drying,
et cetera). The currently proposed models are as follows:

![Mud splatters on the back of a pick-up truck, about two-meters high.](truck.jpg){width=40%}

## Percolation + Cellular Automat(ish)

This model is intended to simulate the effect of uniform, random spray of mud on a vehicle using an iterative percolation with rules from cellular automata. The particles in the mud stick preferentially where mud is already present, with directional weighting. The model involves the successive application of the percolation model, i.e., each cell will be assigned to "mud" or "clean" with some constant probability $p_m$. After each step, mud will stick to the surface with a probability proportional to the number of muddy cells above it using a Moore neighborhood (to ensure one axis of symmetry). Cells with mud from previous steps will remain muddy, but new muddy cells with no muddy neighbors disappear.

![Soy milk in a jar leaves a similar pattern behind after shaking.](soymilk.jpg){width=40%}

This process will be repeated until some level of saturation of the
region. Experiments will include varying the density of the mud spray
(i.e., the probability of the cell acquiring mud, $p_m$), varying the
probability of the mud sticking to the surface and its relationship to
the number of surrounding muddy cells.

## Mud-agents come from the bottom

This model simulates the process of mud spraying from below. Mud-agents
rise from below in a two-dimensional, continuous space. Mud agents have
a certain amount of energy, and they lose energy via the friction of the
space. Empty space (i.e. the car's surface) has a much lower friction
than mud, to which other mud tends to stick. Experiments include:

- Varying initial starting state, e.g., empty space vs. a seed
  percolation.

- Varying initial mud-agent energy distributions

- Introducing gravity (mechanism still in brainstorming process)

## Thin film falling

This model is intended to simulate the process of a uniform film of
sediment suspended in water falling, rapidly depositing the sediment on
the surface, and drying using an agent-based model. The initial
condition will be a uniform "film" of agents representing mud particles
under the influence of gravity and thus with noisy velocity downwards
(though not uniformly so). Agents which are surrounded by a large number
of other agents will move more slowly than agents on their own (i.e.,
that are carried more by the water). Agents' hydration will also be
tracked proportional to time since the start of the simulation.
Dehydration will also cause the agents to slow and eventually come to a
stop as they spend more time on the surface to mimic drying. This should
provide a mechanism for clumping together. Experiments will include
varying the noisiness of the initial agent velocities and direction of
travel, altering the speed of dehydration, and alternating the strength
of the neighborhood-slowing mechanism.

## Method

We implement the thin-film model as a two-dimensional agent-based
simulation, adapted from the Vicsek/boids models discussed in class.
Each agent is a parcel of mud carried in a falling film of water.
Instead of aligning with one another as in the Vicsek model, agents fall
under gravity, are slowed by crowding, and gradually dry out.

**Domain and initial conditions.** The simulation runs in a square
domain of side $L$, periodic in the horizontal direction ($x$). The
bottom edge ($y = 0$) is a sticky boundary representing the place where
the film comes to rest. We place $N = \rho L^2$ agents uniformly at
random, where $\rho$ is the agent density, so the film starts as a
uniform sheet. Every agent begins fully hydrated ($h_i = 1$) and pointed
straight down. Each agent $i$ gets a fixed base speed
$v_i = v_0(1 + \sigma_v \xi_i)$, with $\xi_i \sim \mathcal{N}(0,1)$, so
some parcels naturally fall faster than others.

**Direction of travel.** At each time step, agent $i$ moves at an angle
$$\theta_i = -\tfrac{\pi}{2} + \eta\, u_i, \qquad u_i \sim \mathcal{U}(-\pi, \pi),$$
so agents fall downward with angular noise of strength $\eta$.

**Crowding.** Agents within the influence radius $r_0$ of each other
slow each other down, and how much depends on where the neighbor sits.
For agent $i$ and a neighbor $j$ at offset $\mathbf{d}_{ij}$, let
$c_{ij} = -d_{ij,y}/|\mathbf{d}_{ij}|$ be the cosine of the angle
between $\mathbf{d}_{ij}$ and the downward direction. The neighbor's
weight is
$$w_{ij} = w_\text{back} + (w_\text{front} - w_\text{back})\,\frac{1 + c_{ij}}{2},$$
which equals $w_\text{front}$ for a neighbor directly below and
$w_\text{back}$ for one directly above. We use
$w_\text{back} > w_\text{front}$, so mud piling up behind an agent slows
it more than mud ahead of it. The agent's weighted neighbor count is
$n_i = \sum_j w_{ij}$.

**Drying.** Every agent loses hydration at a constant rate $\gamma$.
Agents that have reached the bottom edge lose an extra $\gamma_s$ per
unit time:
$$h_i(t + \Delta t) = \max\!\left(0,\; h_i(t) - \Delta t\,(\gamma + \gamma_s \ell_i)\right),$$
where $\ell_i = 1$ once agent $i$ has landed and $0$ before.

**Speed.** Crowding and drying together set the agent's speed:
$$s_i = \frac{v_i\, h_i}{1 + k\, n_i},$$ where $k$ is the crowding
strength. An isolated, wet agent moves at its base speed, and a fully
dried agent stops ($h_i = 0$).

**Separation.** To keep agents from piling up at the same point, any two
agents closer than $r_\text{sep}$ push each other apart along the line
between them. The push has magnitude
$1 - |\mathbf{d}_{ij}|/r_\text{sep}$, so it is zero at distance
$r_\text{sep}$ and strongest at contact. Agent $i$'s total separation
force $\mathbf{F}_i$ is the sum of these pushes, scaled by the
separation strength $\beta$.

**Position update.** Each step, positions update as
$$\mathbf{x}_i(t + \Delta t) = \mathbf{x}_i(t) + \Delta t \left[ s_i (\cos\theta_i, \sin\theta_i) + \beta\, \mathbf{F}_i \right].$$
Horizontal positions wrap around the periodic boundary. An agent that
reaches $y \le 0$ is placed at $y = 0$ and marked as landed, after which
it dries faster. Neighbor searches use a k-d tree
(`scipy.spatial.cKDTree`) with periodic boundaries.

**Experiments.** Starting from the baseline values in Table 1, we will
vary (i) the angular noise $\eta$ and the spread of initial speeds
$\sigma_v$, (ii) the drying rates $\gamma$ and $\gamma_s$, and (iii) the
crowding strength $k$ along with the front/back asymmetry
$w_\text{back}/w_\text{front}$. For each setting, we will check whether
the deposited agents form arched "frown" clusters like those in Figures
1--3.

  Parameter                      Symbol                            Value
  ------------------------------ --------------------------------- ------------
  Parameter                      Symbol                            Value
  Domain size                    $L$                               32
  Agent density                  $\rho$                            10
  Influence radius               $r_0$                             0.3
  Base speed                     $v_0$                             0.3
  Speed variation                $\sigma_v$                        0.05
  Angular noise                  $\eta$                            0.1
  Crowding strength              $k$                               1
  Front / back weights           $w_\text{front}, w_\text{back}$   0.5, 2.3
  Drying rate (all / landed)     $\gamma, \gamma_s$                0.01, 0.03
  Separation radius / strength   $r_\text{sep}, \beta$             0.1, 0.6
  Time step / duration           $\Delta t$, $T$                   1, 100

  : Baseline parameters for the thin-film model.

![Result based on the parameters above of the thin film falling](img/A4_last_frame.png){width=40%}

## Stochastic lattice deposition

Our second class of approaches model the accumulation of mud on a
vehicle surface using two stochastic deposition rules on a
two-dimensional square lattice. Each site is initially occupied with
probability $p_m$. At each step, we sample a new set of candidates by
independently selecting each site at the same probability. Occupied
sites will remain occupied throughout the run duration. Both lattice
dimensions have periodic boundaries.

**Direct-impact percolation** Assuming sediment is flung up from the
road surface, we modeled direct angled impact deposition. We implemented
this by allowing a candidate to stick if it encounters existing mud
directly above, diagonally above on either side, or immediately to the
left or right, but not below. All candidates are evaluated
simultaneously against the lattice at the start of the time step, and
those that fail to attach are removed. The baseline uses a
$100 \times 100$ lattice, $p_m = 0.001$, and runs for 200 time steps.

![In the direct-angle impact baseline, deposits remained sparse through step 190 ($100 \times 100$ lattice, $p_m = 0.001$).](img/impact_190.png){#fig:directangle width=40%}

**Sliding percolation** In this implementation, we assume candidates can
move vertically before attaching. On each pass, a candidate sticks if
there is existing mud directly below, diagonally below on either side,
or immediately to the left or right. Unattached particles shift one row
down before the next pass, and newly attached particles can support
further attachment on following passes. Each batch gets 200 passes; our
baseline implementation here uses a $200 \times 200$ lattice,
$p_m = 0.008$, and 500 time steps.

The sliding lattice model produced branched, dendritic deposits. A
possible explanation is that protruding tips intercept descending
particles and reduce deposition beneath them.

![Emergent dendritic patterns at step 25 in the sliding percolation model.](img/sliding_25.png){#fig:sliding25 width=40%}

250 time steps later, the entire lattice is heavily saturated, and our
target shape is not reproduced.

![Highly overfilled lattice at step 275.](img/sliding_275.png){#fig:slide275 width=40%}

## Things to add:

### Analysis

For every model, and for the photographs in Figures 1--3, we will
measure the deposited mud using the following statistics:

- **Number of arches** per unit width of surface.

- **Arch width**: the horizontal distance between the two ends of an
  arch, averaged over all arches.

- **Arch aspect ratio**: the height of an arch's peak divided by its
  width.

To identify arches, we reduce the deposited mud to a height profile
$y(x)$ along the surface and treat each stretch between neighboring
local minima as one arch. A model reproduces the pattern if its
statistics match those of the real mud across a range of parameters.

### Networks

To compare patterns across models, we will convert each final state into
a network. Nodes are mud particles (agents, or muddy cells in the
cellular automaton), and two nodes are connected if they are within
distance $r$ of each other. Connected components correspond to mud
clusters, and we will compare the cluster size distribution, degree
distribution, and clustering coefficient across models and against
networks built from the photographs.
