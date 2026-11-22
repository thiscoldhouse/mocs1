---
title: "Mud splatters on cars"
subtitle: "A MOCS1 project proposal"
author: "Callie, Ale, Raghav, Sam (aka team CARS!)"
documentclass: article
classoption:
  - 11pt
geometry:
  - margin=0.85in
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
  - \fancyhead[L]{\small\textit{Tech Jam did not take place}}
  - \fancyhead[R]{\small\textit{An event autoethnography of Vermont Tech Jam 2026}}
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

# Project Description

Dirty cars, at least in Vermont, have a specific and easily identifiable mud splatter pattern. The pattern is similar all around the car, and has a left/right symmetry, but not am up/down one. We therefore hypothesize that aerodynamics are (mercifully) not a primary mechanism. Instead, we look to the source of the mud as the mechanism that breaks the up/down symmetry.

![Mud splatter pattern on a relatively less dirty car, at least by Ale's standards.](img/mud2.jpg){width=60%}

We propose to model this pattern using variations on two methods: a random walk aggregation model, and a cellular automata model, both seeded with an initial percolation. 

![When cars get much dirtier, their mud splatter patterns retain the same basic structure, even though they have accumulated more debris.](img/mud1.jpg){width=60%}


## Random walk

To simulate the mud direction, walkers will start somewhere along the bottom of our grid, with a heavy bias for flowing upwards. Walkers attach once they reach seeds or other walkers. We will examine several ways of starting the walkers. For example, each new walker can begin on a random square at the bottom, or at a corner.

![The pattern does not seem to change its basic characteristics when looking at different parts of the car.](img/mud3.jpg){width=60%}


## Cellular automata

Similar to above, after our seed percolation, we will make a cellular automata model where each seed moves if it is completely surrounded by empty spaces, using a Moore neighborhood. If a cell does have a neighbor, however, it becomes "stuck." There are endless variations to this, and it is ultimately a similar approach to the one described above. For example, we can percolate and have them all move randomly, or we can have them come from a direction.

## Additional avenues and mechanisms to explore

We will also explore mechanisms like height, friction, wetness, and energy. For example, particles that stick can occupy the same space, which we can interpret as height. The surface might have a certain amount of innate friction, which slows down particles, eventually causing them to stick, and maybe other particles are more sticky than the painted car surface. We can also specify that particles dry out as they move, making them increasingly stuck.

Finally, there is a robust literature on sedemintology that Sam, a last minute addition to our team, has begun to explore.


# Literature review

There is a lot of work on splashing on cars, but it is about designing cars, not about the neat patterns that mud leaves behind. Alternatively, there is a lot of work on the patterns that single droplets leave. I have not been able to find any work that replicates the aesthetics of mud patterns in this way.


- [Surface contamination of cars: A review](https://journals.sagepub.com/doi/10.1177/0954407017695141?)
- [Splash Dynamics of Paint on Dry, Wet, and Cooled Surfaces](https://www.mdpi.com/2311-5521/1/2/12?utm_source)
- [Drop Impact on a Solid Surface](https://www.annualreviews.org/content/journals/10.1146/annurev-fluid-122414-034401?)
- [The role of drop shape in impact and splash ](https://www.nature.com/articles/s41467-021-23138-4?)
- [Practice of vehicle soiling investigations:A review](https://www.sciencedirect.com/science/article/abs/pii/S030193221100098X?)
- [Investigation into the dynamics of wheel spray released from a rotating tyre of a simplified vehicle model](https://www.sciencedirect.com/science/article/pii/S0167610518307669?)
- [Spreading Dynamics and Splatters of Mud Droplets Impinging on Horizontal and Inclined Surfaces](https://www.airitilibrary.com/Article/Detail/02556073-N202404110010-00002)
