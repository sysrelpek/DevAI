

<!-- Experimental Badge -->
![Experimental](https://shields.io)


## DevAI - Autonomous Engineering Workspace

```
DevAI is an extensible, pluggable AI development environment built entirely 
on an inside-out **Hexagonal / Bounded Context Architecture**. 
It isolates local system operations from AI orchestration logic using your 
primary interface as a decoupled central mediator.
```

### Honeycomb Architectural Layout
```  

* `ui/`:          The Head Division. Houses your visual desktop window components and 
                  coordinates traffic streams across contexts.

* `hex_toolbox/`: Cell 1. Pure local filesystem mechanics. Builds ASCII paths 
                  and flattens directory logs entirely without internet connections.

*  `hex_git/`:    Cell 2. Automated Git tracking controls for staging uncommitted code differentials.

*  `hex_runner/`: Cell 3. Local background execution subprocess shell used to trap runtime test logs 
                  for autonomous self-healing.

*  `hex_agent/`:  Cell 4. Prompt context optimizer. Layers streams cleanly into Zone 1, 2, and 3 cache
                  structures before executing real cloud HTTP connections.



   _________               _________ 
  /         \             /         \
 /           \           /           \
/             \_________/             \
-   Toolbox    _________      Git     -
\             /         \             / 
 \           /           \           /
  \_________/             \_________/
   _________       UI      _________
  /         \             /         \ 
 /           \           /           \
/             \_________/             \
-    Runner    _________     Agent    -
\             /         \             /
 \           /           \           /
  \_________/             \_________/ 

```
