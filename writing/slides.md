---
title: "Modeling Uneven Deposition DYnamics with Cellular Automata Rules+ (MUDDYCAR+)"
author: "Callie, Ale, Raghav, Sam (CARS)"
csl: ieee.csl
theme: metropolis
fonttheme: serif
fontsize: 13pt
aspectratio: 169
header-includes:
- \usepackage{xcolor}
- \usepackage{tikz}
- \usepackage{multirow}
- \usetikzlibrary{positioning,shapes.geometric,arrows.meta}
- \definecolor{darkbg}{HTML}{171D1C}
- \definecolor{lighttext}{HTML}{FFFFFF}
- \definecolor{darktext}{HTML}{171D1C}
- \definecolor{accent}{HTML}{DB9D47}
- \definecolor{accent2}{HTML}{8CC084}
- \setbeamercolor{background canvas}{bg=lighttext}
- \setbeamercolor{normal text}{fg=darktext,bg=lighttext}
- \setbeamercolor{title}{fg=darkbg,bg=accent!80}
- \setbeamercolor{frametitle}{fg=darktext,bg=accent!80}
- \setbeamercolor{structure}{fg=accent}
- \setbeamercolor{alerted text}{fg=accent}
- \setbeamercolor{item}{fg=accent}
- \setbeamercolor{subitem}{fg=accent2}
- \setbeamercolor{section in toc}{fg=accent}
- \setbeamercolor{subsection in toc}{fg=accent2}
- \setbeamercolor{block title}{fg=darkbg,bg=accent!60}
- \setbeamercolor{block body}{fg=darktext,bg=accent!10}
- \setbeamercolor{block title alerted}{fg=darkbg,bg=accent2}
- \setbeamercolor{block body alerted}{fg=darktext,bg=accent2!10}
- \setbeamercolor{block title example}{fg=lighttext,bg=darkbg}
- \setbeamercolor{block body example}{fg=darktext,bg=darkbg!5}
- \setbeamercolor{footline}{fg=darktext,bg=accent!40}
- \setbeamertemplate{navigation symbols}{}
- \setbeamertemplate{itemize item}{\color{accent}\large\textbullet}
- \setbeamertemplate{itemize subitem}{\color{accent!85}\small\textbullet}
- \setbeamertemplate{itemize subsubitem}{\color{accent!70}\tiny\textbullet}
- \metroset{progressbar=none}
- \metroset{progressbar=none}
- \setbeamertemplate{footline}{}

---

# Three mechanisms

## Iterative percolations + CA
- Mud splatters and sticks to mud that it touches
- Mud slides down and sticks when it touches mud

## **Agent based modeling**
- Mud percolates then is a sliding film
- Mud percolates then goes down a Galton board


# Iterative pecolation


## Mud sticks to mud that it touches on contact
- Seed percolation
- Iterative percolations whose particles stick under certain rules
- Moore neighborhood where the cell stays if all the cells above it (and next to it)

## Mud slides down and sticks to md
- Seed percolation
- Iterative percolation whose particles slide down until they touch mud then stick

# Mud sticks to mud that it touches on contact

\centering 

(see gif)

# 
\centering
![](img/impact_190.png)

#

\centering
![](img/sliding_25.png)

# 

\centering
![](img/sliding_275.png)

# Mud as a film of random percolation

- Particles fall (gravity)
- Slow down over time (friction/drying/adhesion)
- Slow when they are close to other particles (cohesion)
- More when particles are above than below (slide faster in each other's wet wake)

# 
\centering
![](img/A4_last_frame.png)

# Mud as a film that slides down a Galton board

\centering
![](img/Galton_box.jpg)

# Mud as a film that slides down a Galton board

- Mud percolates onto a Galton board in waves
- When drop hits a peg or mud that has already stuck, it either sticks or gets knocked diagonally left or right and keeps sliding. 
- Stuck drops become mud, which later drops treat like pegs
- Drops that reach the bottom edge drain off

# 



# Validation 

- 
