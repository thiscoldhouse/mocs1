---
title: "Mud splatters on cars"
subtitle: "A MOCS1 project presubmission"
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


Our goal is to determine whether and by what mechanism mud “frowns” on cars — which are ubiquitous in muddy Vermont — can be described using simple mathematical models described in class. An example of these frowns is provided in Figures 1 and 2, though the pattern (or perhaps similar patterns) may be visible in other media, such as deposition from suspended sediment (soy milk) shown in Figure 3. 

![Mud splatter pattern on a relatively less dirty car, at least by Ale's standards.](img/mud2.jpg){width=40%}

As all of the theoretical models which we have speculated may be the cause of the patterns are thus far unsatisfying as mechanisms, our project will involve a number of potential models which will be evaluated for their ability to capture the same patterns using simple, physically plausible mechanisms (gravity, friction, spray force, drying, et cetera). The currently proposed models are as follows: 

![Mud splatters on the back of a pick-up truck, about two-meters high.](truck.jpg){width=40%}

## Percolation + Cellular Automat(ish)

This model is intended to simulate the effect of uniform, random spray of mud on a vehicle using an iterative percolation with rules from cellular automata. The particles in the mud stick preferentially where mud is already present, with directional weighting. 
The model involves the successive application of the percolation model, i.e., each cell will be assigned to “mud” or “clean” with some constant probability $p_m$. After each step, mud will stick to the surface with a probability proportional to the number of muddy cells above it using a Moore neighborhood (to ensure one axis of symmetry). Cells with mud from previous steps will remain muddy, but new muddy cells with no muddy neighbors disappear. 

![Soy milk in a jar leaves a similar pattern behind after shaking.](soymilk.jpg){width=40%}

This process will be repeated until some level of saturation of the region. Experiments will include varying the density of the mud spray (i.e., the probability of the cell acquiring mud, $p_m$), varying the probability of the mud sticking to the surface and its relationship to the number of surrounding muddy cells. 

## Mud-agents come from the bottom

This model simulates the process of mud spraying from below. Mud-agents rise from below in a two-dimensional, continuous space. Mud agents have a certain amount of energy, and they lose energy via the friction of the space. Empty space (i.e. the car’s surface) has a much lower friction than mud, to which other mud tends to stick. Experiments include:

* Varying initial starting state, e.g., empty space vs. a seed percolation.
* Varying initial mud-agent energy distributions
* Introducing gravity (mechanism still in brainstorming process)


## Thin film falling

This model is intended to simulate the process of a uniform film of sediment suspended in water falling, rapidly depositing the sediment on the surface, and drying using an agent-based model. 
The initial condition will be a uniform “film” of agents representing mud particles under the influence of gravity and thus with noisy velocity downwards (though not uniformly so). Agents which are surrounded by a large number of other agents will move more slowly than agents on their own (i.e., that are carried more by the water). Agents’ hydration will also be tracked proportional to time since the start of the simulation. Dehydration will also cause the agents to slow and eventually come to a stop as they spend more time on the surface to mimic drying. This should provide a mechanism for clumping together. Experiments will include varying the noisiness of the initial agent velocities and direction of travel, altering the speed of dehydration, and alternating the strength of the neighborhood-slowing mechanism. 

